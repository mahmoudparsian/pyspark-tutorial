"""
basic_map.py: transform every element of an RDD with map().

usage: spark-submit basic_map.py
"""
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("basic-map").getOrCreate()
sc = spark.sparkContext

nums = sc.parallelize([1, 2, 3, 4, 5])
print("nums    =", nums.collect())

# map() is a 1-to-1 transformation: one output element per input element
by_two = nums.map(lambda x: x + 2)
print("by_two  =", by_two.collect())

squared = nums.map(lambda x: x * x)
print("squared =", squared.collect())

# the output type can differ from the input type: int -> (int, int)
pairs = nums.map(lambda x: (x, x * x * x))
print("pairs   =", pairs.collect())

spark.stop()
