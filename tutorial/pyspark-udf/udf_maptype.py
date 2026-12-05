"""
udf_maptype.py: a Python UDF that returns a MapType column.

usage: spark-submit udf_maptype.py
"""
from pyspark.sql import Row, SparkSession
from pyspark.sql import types as T
from pyspark.sql import functions as F
from pyspark.sql.functions import udf

spark = SparkSession.builder.appName("udf-maptype").getOrCreate()

data = spark.createDataFrame([
    Row(zip_code="94087", city="Sunnyvale"),
    Row(zip_code="94088", city="Cupertino"),
    Row(zip_code="95055", city="Santa Clara"),
    Row(zip_code="95054", city="Palo Alto"),
])
data.show()

@udf(T.MapType(T.StringType(), T.StringType()))
def create_structure(zip_code, city):
    return {zip_code: city}

with_map = data.withColumn("structure", create_structure(data.zip_code, data.city))
with_map.printSchema()
with_map.show(truncate=False)

# each row as a JSON string
for row in with_map.select(F.to_json(F.struct("*")).alias("json")).collect():
    print(row.json)

spark.stop()
