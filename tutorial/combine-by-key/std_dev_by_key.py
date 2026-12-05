"""
std_dev_by_key.py: find the mean and (population) standard deviation
per key in one pass with combineByKey().

usage: spark-submit std_dev_by_key.py
"""
import math

from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("std-dev-by-key").getOrCreate()
sc = spark.sparkContext

data = [("A", 2.0), ("A", 4.0), ("A", 9.0),
        ("B", 10.0), ("B", 20.0),
        ("Z", 3.0), ("Z", 5.0), ("Z", 8.0), ("Z", 12.0)]
rdd = sc.parallelize(data)

# the combiner C is a triplet: (sum(x), sum(x*x), count)
sums = rdd.combineByKey(
    lambda x: (x, x * x, 1),
    lambda c, x: (c[0] + x, c[1] + x * x, c[2] + 1),
    lambda c1, c2: (c1[0] + c2[0], c1[1] + c2[1], c1[2] + c2[2]),
)
print("(key, (sum, sum_of_squares, count)) =", sorted(sums.collect()))

def mean_and_std_dev(c):
    sum_x, sum_x2, n = c
    mean = sum_x / n
    std_dev = math.sqrt(sum_x2 / n - mean * mean)
    return (mean, round(std_dev, 6))

mean_std = sums.mapValues(mean_and_std_dev)
print("(key, (mean, std_dev)):")
for row in sorted(mean_std.collect()):
    print("  ", row)

spark.stop()
