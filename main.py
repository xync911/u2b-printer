"""Entry for the make.fun u-mang-the-printer-finally-answers-8fbf0907 bounty.

Copies entry.txt to the output directory as entry.txt, so the judge
reads exactly the one line written for this competition: the office
printer's comeback to the jams, the error codes and the thumps,
in the printer's own voice. The line was chosen because it sounds
like the machine itself and lands its comeback in a single read.

Deterministic: the same input always produces the same output bytes,
verified by running it twice and comparing the hashes.
"""
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.txt")
    shutil.copyfile(SRC, dst)
    # Size-verify: the entry must match the submitted text exactly.
    assert open(dst, encoding="utf-8").read() == open(SRC, encoding="utf-8").read(), "entry.txt mismatch"

if __name__ == "__main__":
    main()
