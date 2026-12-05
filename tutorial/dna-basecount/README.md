# DNA Base Counting

DNA base counting counts the number of `A`s, `T`s, `C`s, `G`s, and `N`s
(`N` = undefined code) in a set of DNA sequences. It is word count with
characters instead of words. (The problem is covered in detail in
chapter 24 of the book *Data Algorithms*.)

Input: [`dna_seq.txt`](dna_seq.txt), one sequence per line:

```text
ATATCCCCGGGAT
ATCGATCGATAT
```

The program solves the problem three ways:

1. **Without an in-mapper combiner**: emit `(base, 1)` for every base
   (25 pairs for 25 bases).
2. **With an in-mapper combiner**: count the bases of one sequence in a
   Python dictionary first, and emit at most one pair per distinct base
   (8 pairs). Less data is shuffled.
3. **With an external Python function**: the mapper lives in
   [`basemapper.py`](basemapper.py) and is shipped to the executors with
   `sc.addPyFile()` (or `spark-submit --py-files basemapper.py`).

```bash
spark-submit tutorial/dna-basecount/dna_base_count.py
```

<!-- code: dna_base_count.py -->
```python
"""
dna_base_count.py: count DNA bases (A, T, C, G, ...) three ways:
  1. emit (base, 1) for every base
  2. in-mapper combiner: count bases per sequence first
  3. use a mapper function from an external Python module (basemapper.py)

usage: spark-submit dna_base_count.py [input-path]
"""
import sys
from collections import Counter
from pathlib import Path

from pyspark.sql import SparkSession

HERE = Path(__file__).resolve().parent
input_path = sys.argv[1] if len(sys.argv) > 1 else str(HERE / "dna_seq.txt")

spark = SparkSession.builder.appName("dna-base-count").getOrCreate()
sc = spark.sparkContext

recs = sc.textFile(input_path)
print("sequences =", recs.collect())

# 1. one (base, 1) pair per base: simple, but many intermediate pairs
pairs = recs.flatMap(lambda seq: [(base, 1) for base in seq])
print("\n1. (base, 1) pairs emitted =", pairs.count())
print("   base counts =", sorted(pairs.reduceByKey(lambda x, y: x + y).collect()))

# 2. in-mapper combiner: at most 4 pairs per sequence
def mapper(seq):
    return list(Counter(seq).items())

combined = recs.flatMap(mapper)
print("\n2. (base, count) pairs emitted =", combined.count())
print("   base counts =", sorted(combined.reduceByKey(lambda x, y: x + y).collect()))

# 3. ship a Python module to the executors with addPyFile(), then import it
sc.addPyFile(str(HERE / "basemapper.py"))
import basemapper  # noqa: E402  (importable only after addPyFile)

external = recs.flatMap(basemapper.mapper)
print("\n3. base counts =", sorted(external.reduceByKey(lambda x, y: x + y).collect()))

spark.stop()
```
<!-- /code -->

<!-- output: dna_base_count.py -->
```text
sequences = ['ATATCCCCGGGAT', 'ATCGATCGATAT']

1. (base, 1) pairs emitted = 25
   base counts = [('A', 7), ('C', 6), ('G', 5), ('T', 7)]

2. (base, count) pairs emitted = 8
   base counts = [('A', 7), ('C', 6), ('G', 5), ('T', 7)]

3. base counts = [('A', 7), ('C', 6), ('G', 5), ('T', 7)]
```
<!-- /output -->

## Original shell sessions

* [Without in-mapper combiner](./dna-basecount.md) (Spark 1.6.0, Python 2.7)
* [With in-mapper combiner](./dna-basecount2.md) (Spark 1.6.0, Python 2.7)
* [With an external Python function](./dna-basecount3.md) (Spark 1.6.1, Python 2.7)
