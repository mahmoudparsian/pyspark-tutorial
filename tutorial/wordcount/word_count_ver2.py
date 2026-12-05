"""
word_count_ver2.py: word count, step by step: prints every
intermediate RDD so you can see what each transformation does.

usage: spark-submit word_count_ver2.py <input-path>
"""
import sys

from pyspark.sql import SparkSession

if __name__ == "__main__":

    if len(sys.argv) != 2:
        print("usage: spark-submit word_count_ver2.py <input-path>", file=sys.stderr)
        sys.exit(-1)

    #   sys.argv[0] is the name of the script.
    #   sys.argv[1] is the first parameter
    input_path = sys.argv[1]
    print("input_path:", input_path)

    # create an instance of a SparkSession as spark
    spark = SparkSession.builder.appName("wordcount").getOrCreate()

    # create SparkContext as sc
    sc = spark.sparkContext

    # create RDD from a text file
    textfile_rdd = sc.textFile(input_path)
    print("textfile_rdd    =", textfile_rdd.collect())

    words_rdd = textfile_rdd.flatMap(lambda line: line.split(" "))
    print("words_rdd       =", words_rdd.collect())

    pairs_rdd = words_rdd.map(lambda word: (word, 1))
    print("pairs_rdd       =", pairs_rdd.collect())

    frequencies_rdd = pairs_rdd.reduceByKey(lambda a, b: a + b)
    # reduceByKey() does not guarantee an order: sort for display
    print("frequencies_rdd =", sorted(frequencies_rdd.collect()))

    # done!
    spark.stop()
