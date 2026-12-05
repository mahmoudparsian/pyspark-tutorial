"""
kafka_source.py: define a Structured Streaming source that reads a Kafka
topic. (The old DStream API, pyspark.streaming.kafka.KafkaUtils, was
removed in Spark 3.0.)

The Kafka connector is not part of PySpark; add it with --packages:

usage: spark-submit \
         --packages org.apache.spark:spark-sql-kafka-0-10_2.13:4.3.0 \
         kafka_source.py [bootstrap-servers] [topic]

Without a running Kafka broker, the program only defines the stream and
prints its schema; with a broker, pass --run as the third argument to
print word counts to the console until you press Ctrl-C.
"""
import sys

from pyspark.sql import SparkSession
from pyspark.sql import functions as F

servers = sys.argv[1] if len(sys.argv) > 1 else "localhost:9092"
topic = sys.argv[2] if len(sys.argv) > 2 else "words"
run = len(sys.argv) > 3 and sys.argv[3] == "--run"

spark = SparkSession.builder.appName("kafka-source").getOrCreate()

# replaces KafkaUtils.createDirectStream(ssc, [topic], {"metadata.broker.list": servers})
records = (spark.readStream
           .format("kafka")
           .option("kafka.bootstrap.servers", servers)
           .option("subscribe", topic)
           .option("startingOffsets", "earliest")
           .load())
print("records.isStreaming =", records.isStreaming)
records.printSchema()

# key and value are bytes: cast them to strings
words = (records
         .select(F.col("value").cast("string").alias("line"))
         .select(F.explode(F.split("line", " ")).alias("word")))
counts = words.groupBy("word").count()

if run:
    query = (counts.writeStream
             .outputMode("complete")
             .format("console")
             .start())
    query.awaitTermination()

spark.stop()
