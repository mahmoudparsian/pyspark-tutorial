"""
add_indices.py: sort (key, value) pairs by value, then number them
with zipWithIndex().

usage: spark-submit add_indices.py
"""
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("add-indices").getOrCreate()
sc = spark.sparkContext

rdd = sc.parallelize([("g1", 2), ("g2", 4), ("g3", 3), ("g4", 8)])
print("rdd                =", rdd.collect())

# swap (key, value) into (value, key) so we can sort by value.
# NOTE: Python 3 does not allow `lambda (x, y): (y, x)`; index the tuple.
swapped = rdd.map(lambda kv: (kv[1], kv[0]))
print("swapped            =", swapped.collect())

print("sortByKey()        =", swapped.sortByKey().collect())
print("sortByKey(False)   =", swapped.sortByKey(False).collect())

# zipWithIndex() adds a 0-based position to each element
indexed = swapped.sortByKey().zipWithIndex()
print("zipWithIndex()     =", indexed.collect())

# rank starting at 1: (rank, group, value)
ranked = indexed.map(lambda t: (t[1] + 1, t[0][1], t[0][0]))
print("(rank, key, value) =", ranked.collect())

spark.stop()
