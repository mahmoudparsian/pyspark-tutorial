#!/usr/bin/env python3
"""
sync_outputs.py: keep the code and output shown in the tutorial pages
identical to the real programs and to what they print on Spark 4.3.0.

A Markdown page marks generated blocks with HTML comments (invisible on
GitHub and on the web site):

    <!-- code: word_count.py -->           the whole program
    <!-- code: ranking.py#rank -->         lines between "# --8<-- [start:rank]"
                                           and "# --8<-- [end:rank]"
    <!-- output: word_count.py -->         everything the program prints
    <!-- output: word_count.py data/words.txt -->   ...with arguments
    <!-- output: ranking.py#rank -->       the part printed after "@@ rank"
    ...generated fenced block...
    <!-- /code -->   or   <!-- /output -->

Programs are run with spark-submit (from $SPARK_HOME, else from PATH) on
--master local[2], from the repository root.

usage:
    python tools/sync_outputs.py            # rewrite the generated blocks
    python tools/sync_outputs.py --check    # exit 1 if any page is stale
"""
import argparse
import os
import re
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BLOCK = re.compile(
    r"(?P<open><!-- (?P<kind>code|output): (?P<target>[^#\s]+)(?:#(?P<section>[\w-]+))?"
    r"(?P<args>(?: [^\s>]+)*) -->\n)(?P<body>.*?)(?P<close><!-- /(?P=kind) -->)",
    re.S,
)
SECTION_OUT = re.compile(r"^@@ ([\w-]+)$", re.M)


def spark_submit():
    home = os.environ.get("SPARK_HOME")
    exe = Path(home, "bin", "spark-submit") if home else shutil.which("spark-submit")
    if not exe:
        sys.exit("spark-submit not found: set SPARK_HOME or `pip install pyspark==4.3.0`")
    return str(exe)


def run(program, args):
    cmd = [spark_submit(), "--master", "local[2]", "--conf", "spark.ui.enabled=false",
           str(program), *args]
    env = dict(os.environ, PYTHONHASHSEED="0", PYTHONWARNINGS="ignore")
    p = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, env=env)
    if p.returncode != 0:
        raise RuntimeError(f"{program} {' '.join(args)} failed:\n{p.stderr[-3000:]}")
    return p.stdout


def code_section(text, section):
    m = re.search(rf"^[ \t]*# --8<-- \[start:{section}\]\n(.*?)^[ \t]*# --8<-- \[end:{section}\]",
                  text, re.S | re.M)
    if not m:
        raise KeyError(f"no code section [{section}]")
    lines = m.group(1).splitlines()
    indent = min((len(l) - len(l.lstrip()) for l in lines if l.strip()), default=0)
    return "\n".join(l[indent:] for l in lines).strip("\n")


def strip_markers(text):
    return re.sub(r"^[ \t]*# --8<-- \[(start|end):[\w-]+\]\n", "", text, flags=re.M)


def output_section(out, section):
    parts = SECTION_OUT.split(out)
    sections = dict(zip(parts[1::2], parts[2::2]))
    if section not in sections:
        raise KeyError(f"program printed no '@@ {section}' section")
    return sections[section]


def blocks(page):
    for m in BLOCK.finditer(page.read_text()):
        yield m


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="only report stale pages")
    ap.add_argument("pages", nargs="*", help="Markdown pages (default: all)")
    opts = ap.parse_args()

    pages = [Path(p).resolve() for p in opts.pages] or sorted(
        p for p in ROOT.rglob("*.md") if not {".git", "build", "zdocs"} & set(p.relative_to(ROOT).parts))

    # run every distinct (program, args) once, in parallel
    jobs = {}
    for page in pages:
        for m in blocks(page):
            if m["kind"] == "output":
                prog = (page.parent / m["target"]).resolve()
                jobs[(prog, tuple(m["args"].split()))] = None
    with ThreadPoolExecutor(max_workers=4) as pool:
        futures = {k: pool.submit(run, *k) for k in jobs}
        for k, f in futures.items():
            jobs[k] = f.result()
            print(f"ran  {k[0].relative_to(ROOT)} {' '.join(k[1])}".rstrip(), file=sys.stderr)

    stale = []
    for page in pages:
        text = page.read_text()

        def render(m):
            prog = (page.parent / m["target"]).resolve()
            if m["kind"] == "code":
                src = prog.read_text()
                body = code_section(src, m["section"]) if m["section"] else strip_markers(src).strip("\n")
                lang = "python" if prog.suffix == ".py" else ("bash" if prog.suffix == ".sh" else "")
            else:
                out = jobs[(prog, tuple(m["args"].split()))]
                body = output_section(out, m["section"]) if m["section"] else out
                body = "\n".join(l.rstrip() for l in body.strip("\n").splitlines())
                lang = "text"
            return f"{m['open']}```{lang}\n{body}\n```\n{m['close']}"

        new = BLOCK.sub(render, text)
        if new != text:
            stale.append(page.relative_to(ROOT))
            if not opts.check:
                page.write_text(new)

    verb = "stale" if opts.check else "updated"
    for p in stale:
        print(f"{verb}: {p}")
    print(f"{len(pages)} pages, {len(jobs)} programs run, {len(stale)} {verb}")
    sys.exit(1 if opts.check and stale else 0)


if __name__ == "__main__":
    main()
