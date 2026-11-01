#!/usr/bin/env python3
"""Build (or with --check, verify) all data figures: fig-bench, fig-detect, fig-ablation.

Usage: python3 paper/scripts/figs/all.py [--check]
Exit status is non-zero if any figure fails (a sidecar differs from the logs, a PDF is missing, or a figure's
totals disagree with the macros in paper/generated/).
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = ['fig_bench.py', 'fig_detect.py', 'fig_ablation.py']


def main():
    args = [a for a in sys.argv[1:] if a == '--check']
    failed = []
    for s in SCRIPTS:
        rc = subprocess.call([sys.executable, os.path.join(HERE, s)] + args)
        if rc:
            failed.append(s)
    mode = 'check' if args else 'build'
    print(f'figs {mode}: ' + ('FAIL in ' + ', '.join(failed) if failed else f'{len(SCRIPTS)} figures OK'))
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
