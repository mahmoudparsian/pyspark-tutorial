"""
basic_filter.py: keep only the RDD elements that satisfy a predicate.

usage: spark-submit basic_filter.py
"""
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("basic-filter").getOrCreate()
sc = spark.sparkContext

nums = sc.parallelize([1, 2, 3, 4, 5, 6, 7])
print("nums  =", nums.collect())

# filter(f) keeps element x if and only if f(x) is True
odds = nums.filter(lambda x: x % 2 == 1)
print("odds  =", odds.collect())

evens = nums.filter(lambda x: x % 2 == 0)
print("evens =", evens.collect())

# a named function works as well as a lambda
def is_big(x):
    return x > 4

print("big   =", nums.filter(is_big).collect())

spark.stop()
