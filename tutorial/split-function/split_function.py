"""
split_function.py: split RDD[String] elements into tokens and key-value pairs.

usage: spark-submit split_function.py
"""
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("split-function").getOrCreate()
sc = spark.sparkContext

# Example-1: split each string into tokens with flatMap()
rdd = sc.parallelize(["abc,de", "abc,de,ze", "abc,de,ze,pe"])
print("rdd                 =", rdd.collect(), " count =", rdd.count())

tokens = rdd.flatMap(lambda x: x.split(","))
print("flatMap(split)      =", tokens.collect(), " count =", tokens.count())

# compare with map(): one list per element (not flattened)
print("map(split)          =", rdd.map(lambda x: x.split(",")).collect())

# Example-2: build (key, value) pairs from the first two tokens
rdd4 = sc.parallelize(["abc,de", "xyz,deeee,ze", "abc,de,ze,pe", "xyz,bababa"])

def first_two(x):
    tokens = x.split(",")
    return (tokens[0], tokens[1])

rdd5 = rdd4.map(first_two)
print("\n(key, value) pairs  =", rdd5.collect())
print("groupByKey()        =", sorted(rdd5.groupByKey().mapValues(list).collect()))

spark.stop()
