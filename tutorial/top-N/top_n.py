"""
top_n.py: find Top-N and Bottom-N elements of an RDD.

usage: spark-submit top_n.py
"""
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("top-n").getOrCreate()
sc = spark.sparkContext

N = 3
nums = sc.parallelize([10, 1, 2, 9, 3, 4, 5, 6, 7])
print("nums =", nums.collect())

# takeOrdered() returns the N smallest; top() returns the N largest
print("bottom-3: takeOrdered(3)            =", nums.takeOrdered(N))
print("top-3:    takeOrdered(3, key=-x)    =", nums.takeOrdered(N, key=lambda x: -x))
print("top-3:    top(3)                    =", nums.top(N))

kv = sc.parallelize([(10, "z1"), (1, "z2"), (2, "z3"), (9, "z4"), (3, "z5"),
                     (4, "z6"), (5, "z7"), (6, "z8"), (7, "z9")])
print("\nkv =", kv.collect())
print("bottom-3 by key = ", kv.takeOrdered(N))
print("top-3 by key    = ", kv.takeOrdered(N, key=lambda x: -x[0]))
print("top-3 by key    = ", kv.top(N, key=lambda x: x[0]))

spark.stop()
