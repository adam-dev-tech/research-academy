#!/usr/bin/env python3
"""A small, safe analysis example for Lesson 30. Standard library only.
All default scores are simulated teaching data, not participant results.
Run: python3 tools/practice_analysis.py
Optional: python3 tools/practice_analysis.py --scores 10 20 30
"""
from __future__ import annotations
import argparse
import math
import statistics
import sys
from typing import Sequence

def describe(scores: Sequence[float]) -> dict[str, int | float | None]:
    """Return simple summaries, rejecting empty or non-finite input."""
    if not scores:
        raise ValueError('Provide at least one score.')
    values=[float(value) for value in scores]
    if not all(math.isfinite(value) for value in values):
        raise ValueError('Every score must be finite; NaN and infinity are not measurements.')
    return {'count':len(values),'mean':statistics.mean(values),'median':statistics.median(values),
            'sample_standard_deviation':statistics.stdev(values) if len(values)>1 else None}

def main() -> int:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--scores',type=float,nargs='+',default=[2,4,6],help='Practice values, not private participant records.')
    args=parser.parse_args()
    try:
        result=describe(args.scores)
    except (ValueError,OverflowError) as exc:
        print('Input error: '+str(exc),file=sys.stderr)
        return 2
    print('PRACTICE ONLY - default scores are simulated, not research findings.')
    print('Input:',args.scores)
    for key,value in result.items():
        print(f"{key}: {'not defined for one value' if value is None else value}")
    print('These summaries do not establish causation, uncertainty, or educational effectiveness.')
    return 0

if __name__=='__main__':
    raise SystemExit(main())
