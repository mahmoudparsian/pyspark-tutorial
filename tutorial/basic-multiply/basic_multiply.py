"""
basic_multiply.py: multiply all elements of an RDD together.

usage: spark-submit basic_multiply.py
"""
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("basic-multiply").getOrCreate()
sc = spark.sparkContext

numbers = sc.parallelize([1, 2, 3, 4])
print("numbers =", numbers.collect())

# the zero value of fold() must be the identity of the operation: 1 for *
product = numbers.fold(1, lambda x, y: x * y)
print("fold    =", product)

print("reduce  =", numbers.reduce(lambda x, y: x * y))

spark.stop()
