"""
bigrams.py: count the frequency of bigrams (pairs of adjacent words).

usage: spark-submit bigrams.py [input-path]
"""
import sys
from pathlib import Path

from pyspark.sql import SparkSession

DATA = Path(__file__).resolve().parents[2] / "data"
input_path = sys.argv[1] if len(sys.argv) > 1 else str(DATA / "bigrams.txt")

spark = SparkSession.builder.appName("bigrams").getOrCreate()
sc = spark.sparkContext

lines = sc.textFile(input_path)
for line in lines.collect():
    print("line:", line)

# a line of n words has n-1 bigrams; bigrams never cross line boundaries
def to_bigrams(line):
    words = line.split(" ")
    return [((words[i], words[i + 1]), 1) for i in range(len(words) - 1)]

bigrams = lines.flatMap(to_bigrams)
print("\nnumber of bigrams =", bigrams.count())

counts = bigrams.reduceByKey(lambda x, y: x + y)
print("unique bigrams    =", counts.count())

print("\nbigram frequencies (most frequent first):")
for bigram, freq in counts.sortBy(lambda kv: (-kv[1], kv[0])).collect():
    print(f"  {freq}  {bigram}")

spark.stop()
