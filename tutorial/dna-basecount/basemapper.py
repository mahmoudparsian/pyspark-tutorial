#!/usr/bin/env python3
"""basemapper.py: in-mapper combiner for DNA base counting."""


def mapper(seq):
    """Return a list of (base, frequency) pairs for one DNA sequence."""
    freq = dict()
    for x in seq:
        if x in freq:
            freq[x] += 1
        else:
            freq[x] = 1
    #
    kv = [(x, freq[x]) for x in freq]
    return kv


if __name__ == "__main__":
    # for testing
    print(mapper("ATCGATCGATAT"))
