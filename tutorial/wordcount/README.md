# Classic Word Count

Word count is the "hello, world" of distributed computing: read text,
split it into words, and count each word.

```text
textFile()       RDD[String]        one element per line
flatMap(split)   RDD[String]        one element per word
map(w -> (w,1))  RDD[(String,int)]  a (word, 1) pair per word
reduceByKey(+)   RDD[(String,int)]  (word, frequency): the 1s are added per word
```

`reduceByKey()` adds values **within each partition first** (a local
combiner) and only then shuffles the partial sums, so very little data
moves across the network.

Input: [`data/words.txt`](../../data/words.txt)

```text
crazy crazy fox jumped
crazy fox jumped
fox is fast
fox is smart
dog is smart
```

## Version 1: `word_count.py`

The input path is an optional command-line argument (default:
`data/words.txt`).

```bash
spark-submit tutorial/wordcount/word_count.py              # or:
spark-submit tutorial/wordcount/word_count.py /path/to/any/file.txt
```

<!-- code: word_count.py -->
```python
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
```
<!-- /code -->

<!-- output: word_count.py -->
```text
input: words.txt
fox	4
crazy	3
is	3
jumped	2
smart	2
dog	1
fast	1
```
<!-- /output -->

## Version 2: `word_count_ver2.py`, step by step

This version prints every intermediate RDD, so you can see exactly what
each transformation does.

```bash
spark-submit tutorial/wordcount/word_count_ver2.py data/words.txt
```

<!-- code: word_count_ver2.py -->
```python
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
```
<!-- /code -->

<!-- output: word_count_ver2.py data/words.txt -->
```text
input_path: data/words.txt
textfile_rdd    = ['crazy crazy fox jumped', 'crazy fox jumped', 'fox is fast', 'fox is smart', 'dog is smart']
words_rdd       = ['crazy', 'crazy', 'fox', 'jumped', 'crazy', 'fox', 'jumped', 'fox', 'is', 'fast', 'fox', 'is', 'smart', 'dog', 'is', 'smart']
pairs_rdd       = [('crazy', 1), ('crazy', 1), ('fox', 1), ('jumped', 1), ('crazy', 1), ('fox', 1), ('jumped', 1), ('fox', 1), ('is', 1), ('fast', 1), ('fox', 1), ('is', 1), ('smart', 1), ('dog', 1), ('is', 1), ('smart', 1)]
frequencies_rdd = [('crazy', 3), ('dog', 1), ('fast', 1), ('fox', 4), ('is', 3), ('jumped', 2), ('smart', 2)]
```
<!-- /output -->

## Shell scripts

[`run_word_count.sh`](run_word_count.sh) and
[`run_word_count_ver2.sh`](run_word_count_ver2.sh) wrap the `spark-submit`
calls; set `SPARK_HOME`, or install PySpark with `pip` so that
`spark-submit` is on your `PATH`.

## Original shell sessions

* [`wordcount.txt`](wordcount.txt) &mdash; step by step, including `saveAsTextFile()` (Spark 1.2.0, Python 2)
* [`wordcount-shorthand.txt`](wordcount-shorthand.txt) &mdash; the whole pipeline in one line (Spark 1.4.0, Python 2)
