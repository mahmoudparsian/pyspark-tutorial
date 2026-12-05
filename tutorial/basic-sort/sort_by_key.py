"""
sort_by_key.py: count words, then sort the (word, frequency) pairs
by key (ascending and descending) and by value.

usage: spark-submit sort_by_key.py [input-path]
"""
import sys
from pathlib import Path

from pyspark.sql import SparkSession

DATA = Path(__file__).resolve().parents[2] / "data"
input_path = sys.argv[1] if len(sys.argv) > 1 else str(DATA / "words.txt")

spark = SparkSession.builder.appName("sort-by-key").getOrCreate()
sc = spark.sparkContext

lines = sc.textFile(input_path)
frequencies = (
    lines.flatMap(lambda line: line.split(" "))
    .map(lambda word: (word, 1))
    .reduceByKey(lambda x, y: x + y)
)
print("number of unique words =", frequencies.count())

print("sortByKey()      =", frequencies.sortByKey().collect())
print("sortByKey(False) =", frequencies.sortByKey(False).collect())

# sortBy() sorts by any function of the element: here, frequency (desc),
# with the word as a tie-breaker so the output is deterministic
by_freq = frequencies.sortBy(lambda kv: (-kv[1], kv[0]))
print("sortBy(-freq)    =", by_freq.collect())

spark.stop()
