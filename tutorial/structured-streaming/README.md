# Structured Streaming (and Kafka)

**Structured Streaming** treats a stream as a table that keeps growing:
you write the same DataFrame code as for batch data, and Spark runs it
incrementally as new data arrives. A streaming query has three parts:

1. a **source**: `spark.readStream.format(...)...load()` (files, Kafka, sockets, ...)
2. **transformations**: ordinary DataFrame operations
3. a **sink**: `df.writeStream.format(...)...start()` (console, files, Kafka, memory, ...)

> **DStreams and `pyspark.streaming.kafka`:** the old DStream API
> (`StreamingContext`) is deprecated, and its Kafka integration,
> `pyspark.streaming.kafka.KafkaUtils`, was **removed in Spark 3.0**
> ([issue #6](https://github.com/mahmoudparsian/pyspark-tutorial/issues/6)).
> On Spark 4.3.0, `import pyspark.streaming.kafka` fails with
> `ModuleNotFoundError`. Use Structured Streaming's Kafka source instead
> (Example 2).

## Example 1: streaming word count

The source is a folder of text files; the query runs with
`trigger(availableNow=True)`, so it processes the files that are there
and stops.

```bash
spark-submit tutorial/structured-streaming/streaming_word_count.py
```

<!-- code: streaming_word_count.py -->
```python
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
```
<!-- /code -->

<!-- output: streaming_word_count.py -->
```text
lines.isStreaming = True
+------+-----+
|  word|count|
+------+-----+
|   fox|    8|
| crazy|    6|
|    is|    6|
|jumped|    4|
| smart|    4|
|   dog|    2|
|  fast|    2|
+------+-----+
```
<!-- /output -->

## Example 2: reading a Kafka topic

The Kafka connector is a separate package. Its version must match Spark
(4.3.0) and Spark's Scala version (2.13):

```bash
spark-submit \
  --packages org.apache.spark:spark-sql-kafka-0-10_2.13:4.3.0 \
  tutorial/structured-streaming/kafka_source.py localhost:9092 words
```

<!-- code: kafka_source.py -->
```python
"""
kafka_source.py: define a Structured Streaming source that reads a Kafka
topic. (The old DStream API, pyspark.streaming.kafka.KafkaUtils, was
removed in Spark 3.0.)

The Kafka connector is not part of PySpark; add it with --packages:

usage: spark-submit \
         --packages org.apache.spark:spark-sql-kafka-0-10_2.13:4.3.0 \
         kafka_source.py [bootstrap-servers] [topic]

Without a running Kafka broker, the program only defines the stream and
prints its schema; with a broker, pass --run as the third argument to
print word counts to the console until you press Ctrl-C.
"""
import sys

from pyspark.sql import SparkSession
from pyspark.sql import functions as F

servers = sys.argv[1] if len(sys.argv) > 1 else "localhost:9092"
topic = sys.argv[2] if len(sys.argv) > 2 else "words"
run = len(sys.argv) > 3 and sys.argv[3] == "--run"

spark = SparkSession.builder.appName("kafka-source").getOrCreate()

# replaces KafkaUtils.createDirectStream(ssc, [topic], {"metadata.broker.list": servers})
records = (spark.readStream
           .format("kafka")
           .option("kafka.bootstrap.servers", servers)
           .option("subscribe", topic)
           .option("startingOffsets", "earliest")
           .load())
print("records.isStreaming =", records.isStreaming)
records.printSchema()

# key and value are bytes: cast them to strings
words = (records
         .select(F.col("value").cast("string").alias("line"))
         .select(F.explode(F.split("line", " ")).alias("word")))
counts = words.groupBy("word").count()

if run:
    query = (counts.writeStream
             .outputMode("complete")
             .format("console")
             .start())
    query.awaitTermination()

spark.stop()
```
<!-- /code -->

Output without a Kafka broker (the stream is defined, not started),
from a run on Spark 4.3.0:

```text
records.isStreaming = True
root
 |-- key: binary (nullable = true)
 |-- value: binary (nullable = true)
 |-- topic: string (nullable = true)
 |-- partition: integer (nullable = true)
 |-- offset: long (nullable = true)
 |-- timestamp: timestamp (nullable = true)
 |-- timestampType: integer (nullable = true)
```

Migrating from DStreams:

| DStreams (removed) | Structured Streaming |
|--------------------|----------------------|
| `from pyspark.streaming.kafka import KafkaUtils` | no import: `spark.readStream.format("kafka")` |
| `KafkaUtils.createDirectStream(ssc, [topic], {"metadata.broker.list": servers})` | `.option("kafka.bootstrap.servers", servers).option("subscribe", topic).load()` |
| `(key, value)` tuples of strings | rows with `key` and `value` as bytes: `col("value").cast("string")` |
| `ssc.start(); ssc.awaitTermination()` | `query = df.writeStream...start(); query.awaitTermination()` |

See the [Structured Streaming + Kafka Integration Guide](https://spark.apache.org/docs/latest/streaming/structured-streaming-kafka-integration.html).
