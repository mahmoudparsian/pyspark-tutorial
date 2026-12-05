"""
map_partitions.py: use mapPartitions() to summarize each partition
(sum, and min/max), then combine the small per-partition results.

usage: spark-submit map_partitions.py
"""
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("map-partitions").getOrCreate()
sc = spark.sparkContext

# Example-1: sum of each partition
rdd = sc.parallelize([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 3)
print("rdd.getNumPartitions() =", rdd.getNumPartitions())
print("rdd.glom().collect()   =", rdd.glom().collect())

# the function gets an iterator over ONE partition and must
# return (or yield) an iterable of results
def adder(iterator):
    yield sum(iterator)

print("partition sums         =", rdd.mapPartitions(adder).collect())

# Example-2: minimum and maximum
data = [10, 20, 3, 4, 5, 2, 2, 20, 20, 10]
rdd = sc.parallelize(data, 3)
print("\nrdd.glom().collect()   =", rdd.glom().collect())

def minmax(iterator):
    first_time = True
    for x in iterator:
        if first_time:
            min_value, max_value = x, x
            first_time = False
        else:
            min_value = min(x, min_value)
            max_value = max(x, max_value)
    # an empty partition contributes nothing
    return [] if first_time else [(min_value, max_value)]

minmax_list = rdd.mapPartitions(minmax).collect()
print("(min, max) per partition =", minmax_list)

# combine the per-partition results: one small list, not the whole data set
minimum = min(t[0] for t in minmax_list)
maximum = max(t[1] for t in minmax_list)
print("minimum =", minimum, " maximum =", maximum)

spark.stop()
