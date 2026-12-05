"""
basic_join.py: join two relations R(K, V1) and S(K, V2) given as text files.

usage: spark-submit basic_join.py [R-path] [S-path]
"""
import sys
from pathlib import Path

from pyspark.sql import SparkSession

DATA = Path(__file__).resolve().parents[2] / "data"
r_path = sys.argv[1] if len(sys.argv) > 1 else str(DATA / "R.txt")
s_path = sys.argv[2] if len(sys.argv) > 2 else str(DATA / "S.txt")

spark = SparkSession.builder.appName("basic-join").getOrCreate()
sc = spark.sparkContext

# each line is "key,value": turn it into a (key, value) pair
def to_pair(line):
    key, value = line.split(",")
    return (key, value)

R = sc.textFile(r_path).map(to_pair)
S = sc.textFile(s_path).map(to_pair)
print("R =", R.collect())
print("S =", S.collect())

# inner join: only keys present in both R and S (k1, k2)
joined = R.join(S)
print("\nR.join(S):")
for row in sorted(joined.collect()):
    print("  ", row)

# left outer join: every key of R; missing S values become None
left = R.leftOuterJoin(S)
print("\nR.leftOuterJoin(S):")
for row in sorted(left.collect(), key=str):
    print("  ", row)

spark.stop()
