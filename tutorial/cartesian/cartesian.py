"""
cartesian.py: cartesian product of two RDDs, rdd1.cartesian(rdd2).

usage: spark-submit cartesian.py
"""
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("cartesian").getOrCreate()
sc = spark.sparkContext

rdd1 = sc.parallelize([("k1", "v1"), ("k2", "v2")])
rdd2 = sc.parallelize([("k3", "v3"), ("k4", "v4"), ("k5", "v5")])
print("rdd1 =", rdd1.collect())
print("rdd2 =", rdd2.collect())

# every element of rdd1 paired with every element of rdd2: 2 x 3 = 6 pairs
rdd3 = rdd1.cartesian(rdd2)
print("rdd1.cartesian(rdd2).count() =", rdd3.count())
for pair in sorted(rdd3.collect()):
    print("  ", pair)

spark.stop()
