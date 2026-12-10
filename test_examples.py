"""Run main.py over the kit's public examples and diff every answer against the reference.

Usage: python3 test_examples.py <kit>/examples
"""

import os
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))


def main() -> int:
    kit = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "examples")
    inp = os.path.join(kit, "input")
    ref = os.path.join(kit, "reference")
    failures = 0
    for name in sorted(os.listdir(inp)):
        if not name.endswith(".in"):
            continue
        stem = name[:-3]
        with tempfile.TemporaryDirectory() as tmp:
            work_in = os.path.join(tmp, "input")
            work_out = os.path.join(tmp, "output")
            os.makedirs(work_in)
            os.makedirs(work_out)
            os.symlink(os.path.join(inp, name), os.path.join(work_in, name))
            env = dict(os.environ, MAKEFUN_INPUT_DIR=work_in, MAKEFUN_OUTPUT_DIR=work_out)
            start = time.perf_counter()
            proc = subprocess.run([sys.executable, os.path.join(HERE, "main.py")],
                                  env=env, capture_output=True, text=True)
            elapsed = time.perf_counter() - start
            got_path = os.path.join(work_out, stem + ".out")
            got = open(got_path).read().strip() if os.path.exists(got_path) else "<missing>"
            want = open(os.path.join(ref, stem + ".out")).read().strip()
            ok = got == want and proc.returncode == 0
            print("%-16s %-4s %.3fs  got=%s want=%s" % (stem, "ok" if ok else "FAIL", elapsed, got[:24], want[:24]))
            if not ok:
                failures += 1
                print(proc.stderr[-400:])
    print("FAILURES:", failures)
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
