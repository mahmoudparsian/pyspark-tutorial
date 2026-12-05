"""
basic_average.py: find the average of all elements of an RDD.

usage: spark-submit basic_average.py
"""
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("basic-average").getOrCreate()
sc = spark.sparkContext

nums = sc.parallelize([1, 2, 3, 4, 5, 6, 7, 8, 20])
print("nums          =", nums.collect())

# map each number to (number, 1), then add the pairs: (sum, count)
sum_and_count = nums.map(lambda x: (x, 1)).fold(
    (0, 0), lambda x, y: (x[0] + y[0], x[1] + y[1])
)
print("sum_and_count =", sum_and_count)

avg = sum_and_count[0] / sum_and_count[1]
print("avg           =", avg)

# numeric RDDs also have a built-in mean()
print("nums.mean()   =", nums.mean())

spark.stop()
