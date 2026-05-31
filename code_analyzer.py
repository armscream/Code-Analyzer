#!/usr/bin/env python3

import sys
import os

# Use local config.py
from config import RESULTS_PATH

# If RESULTS_PATH is not absolute, write to Code_Analyzer folder
if not os.path.isabs(RESULTS_PATH):
    RESULTS_PATH = os.path.join(os.path.dirname(__file__), RESULTS_PATH)

# Redirect stdout to the results file
sys.stdout = open(RESULTS_PATH, "w", encoding="utf-8")

from analyzer.context import AnalyzerContext
from analyzer.reporter import print_finding

from analyzer.passes import (
    unused_symbols,
    hotloops,
    struct_layout,
    simd,
    aos_soa,
    branches,
    lut,
)

def main():
    ctx = AnalyzerContext()

    findings = []

    findings += unused_symbols.run(ctx)
    findings += hotloops.run(ctx)
    findings += struct_layout.run(ctx)
    findings += simd.run(ctx)
    findings += aos_soa.run(ctx)
    findings += branches.run(ctx)
    findings += lut.run(ctx)

    findings.sort(
        key=lambda f: (f.severity_value(), f.score),
        reverse=True,
    )

    for finding in findings:
        print_finding(finding)


if __name__ == "__main__":
    main()