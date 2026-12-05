"""
streaming_word_count.py: word count with Structured Streaming.

Text files dropped into a folder are processed as a stream. Here the
query runs with trigger(availableNow=True): it processes every file that
is already there and then stops, so the program finishes by itself.
(Without the trigger, the query keeps running and picks up new files.)

usage: spark-submit streaming_word_count.py
"""
import shutil
import tempfile
from pathlib import Path

from pyspark.sql import SparkSession
from pyspark.sql import functions as F

DATA = Path(__file__).resolve().parents[2] / "data"

spark = SparkSession.builder.appName("streaming-word-count").getOrCreate()

# the "stream": a folder of text files (here, two copies of words.txt)
input_dir = Path(tempfile.mkdtemp())
for name in ("part-1.txt", "part-2.txt"):
    shutil.copy(DATA / "words.txt", input_dir / name)

# 1. source: read new lines from the folder as an unbounded DataFrame
lines = spark.readStream.format("text").load(str(input_dir))
print("lines.isStreaming =", lines.isStreaming)

# 2. transformation: the same code as for a batch DataFrame
counts = (lines
          .select(F.explode(F.split(F.col("value"), " ")).alias("word"))
          .groupBy("word")
          .count())

# 3. sink: keep the complete result table in memory, as table "word_counts"
query = (counts.writeStream
         .outputMode("complete")
         .format("memory")
         .queryName("word_counts")
         .trigger(availableNow=True)
         .start())
query.awaitTermination()

spark.sql("SELECT * FROM word_counts ORDER BY count DESC, word").show()

shutil.rmtree(input_dir)
spark.stop()
