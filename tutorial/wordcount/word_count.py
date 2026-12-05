"""
word_count.py: the classic word count with RDDs.

usage: spark-submit word_count.py [input-path]
       (default input: data/words.txt of this repository)
"""
import sys
from pathlib import Path

from pyspark.sql import SparkSession

DATA = Path(__file__).resolve().parents[2] / "data"

if __name__ == "__main__":

    # sys.argv[0] is the name of the script; sys.argv[1] is the input path
    input_path = sys.argv[1] if len(sys.argv) > 1 else str(DATA / "words.txt")
    print("input:", Path(input_path).name)

    # create an instance of a SparkSession as spark
    spark = SparkSession.builder.appName("wordcount").getOrCreate()

    # read the input as an RDD[String] (one element per line), then
    # split lines into words, map each word to (word, 1), and add up the 1s
    frequencies = (
        spark.sparkContext.textFile(input_path)
        .flatMap(lambda line: line.split())
        .map(lambda word: (word, 1))
        .reduceByKey(lambda a, b: a + b)
    )

    # print (word, frequency) pairs, most frequent first
    for word, count in frequencies.sortBy(lambda kv: (-kv[1], kv[0])).collect():
        print(f"{word}\t{count}")

    # done!
    spark.stop()
