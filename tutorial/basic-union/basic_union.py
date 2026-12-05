"""
basic_union.py: union two RDDs, then aggregate by key.

usage: spark-submit basic_union.py
"""
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("basic-union").getOrCreate()
sc = spark.sparkContext

rdd1 = sc.parallelize([("k1", 1), ("k2", 2), ("k3", 5)])
rdd2 = sc.parallelize([("k1", 3), ("k2", 4), ("k4", 8)])
print("rdd1 =", rdd1.collect())
print("rdd2 =", rdd2.collect())

# union() keeps duplicates (like SQL's UNION ALL)
rdd3 = rdd1.union(rdd2)
print("rdd3 = rdd1.union(rdd2) =", rdd3.collect())

# reduceByKey() output order is not guaranteed, so sort it for display
rdd4 = rdd3.reduceByKey(lambda x, y: x + y)
print("rdd4 = rdd3.reduceByKey(+) =", sorted(rdd4.collect()))

spark.stop()
