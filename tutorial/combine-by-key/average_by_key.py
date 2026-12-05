"""
average_by_key.py: find the average value per key with combineByKey().

usage: spark-submit average_by_key.py
"""
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("average-by-key").getOrCreate()
sc = spark.sparkContext

data = [("A", 2.0), ("A", 4.0), ("A", 9.0),
        ("B", 10.0), ("B", 20.0),
        ("Z", 3.0), ("Z", 5.0), ("Z", 8.0), ("Z", 12.0)]
rdd = sc.parallelize(data, 2)
print("partitions =", rdd.glom().collect())

# the combiner data structure C is a pair: (sum, count)
sum_count = rdd.combineByKey(
    lambda value: (value, 1),                       # createCombiner: V -> C
    lambda c, value: (c[0] + value, c[1] + 1),      # mergeValue:     C, V -> C
    lambda c1, c2: (c1[0] + c2[0], c1[1] + c2[1]),  # mergeCombiners: C, C -> C
)
print("(key, (sum, count)) =", sorted(sum_count.collect()))

# Python 3 does not allow `lambda (key, (total, count)): ...`,
# so use mapValues(), which only sees the value (total, count)
average_by_key = sum_count.mapValues(lambda c: c[0] / c[1])
print("average by key      =", dict(sorted(average_by_key.collectAsMap().items())))

spark.stop()
