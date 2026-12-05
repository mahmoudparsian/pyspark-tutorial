"""
basic_sum.py: add all elements of an RDD (three ways).

usage: spark-submit basic_sum.py
"""
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("basic-sum").getOrCreate()
sc = spark.sparkContext

numbers = sc.parallelize([1, 2, 3, 4])
print("numbers =", numbers.collect())

# fold(zero, op): zero is the identity element of op (0 for +)
total = numbers.fold(0, lambda x, y: x + y)
print("fold    =", total)

# reduce(op): no zero value, so the RDD must not be empty
print("reduce  =", numbers.reduce(lambda x, y: x + y))

# sum(): built-in action for numeric RDDs
print("sum()   =", numbers.sum())

spark.stop()
