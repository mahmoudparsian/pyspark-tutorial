"""
dna_base_count.py: count DNA bases (A, T, C, G, ...) three ways:
  1. emit (base, 1) for every base
  2. in-mapper combiner: count bases per sequence first
  3. use a mapper function from an external Python module (basemapper.py)

usage: spark-submit dna_base_count.py [input-path]
"""
import sys
from collections import Counter
from pathlib import Path

from pyspark.sql import SparkSession

HERE = Path(__file__).resolve().parent
input_path = sys.argv[1] if len(sys.argv) > 1 else str(HERE / "dna_seq.txt")

spark = SparkSession.builder.appName("dna-base-count").getOrCreate()
sc = spark.sparkContext

recs = sc.textFile(input_path)
print("sequences =", recs.collect())

# 1. one (base, 1) pair per base: simple, but many intermediate pairs
pairs = recs.flatMap(lambda seq: [(base, 1) for base in seq])
print("\n1. (base, 1) pairs emitted =", pairs.count())
print("   base counts =", sorted(pairs.reduceByKey(lambda x, y: x + y).collect()))

# 2. in-mapper combiner: at most 4 pairs per sequence
def mapper(seq):
    return list(Counter(seq).items())

combined = recs.flatMap(mapper)
print("\n2. (base, count) pairs emitted =", combined.count())
print("   base counts =", sorted(combined.reduceByKey(lambda x, y: x + y).collect()))

# 3. ship a Python module to the executors with addPyFile(), then import it
sc.addPyFile(str(HERE / "basemapper.py"))
import basemapper  # noqa: E402  (importable only after addPyFile)

external = recs.flatMap(basemapper.mapper)
print("\n3. base counts =", sorted(external.reduceByKey(lambda x, y: x + y).collect()))

spark.stop()
