#!/usr/bin/env python3
"""Builds the second batch of Basic Fluid Mechanics lessons (rest of the 2026 paper) with the same template as build_fluid_lessons.py.
Data: tools/fluid2_b1.py .. fluid2_b4.py (each lesson = SOL lines, narration N, titles T, draw() code, plus pointer targets in P).
Run from the repository root:  python3 tools/build_fluid_lessons2.py   then   python3 tools/build_catalog.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_fluid_lessons as B
import fluid2_all
B.HEAD += fluid2_all.HELP
for k in fluid2_all.L:
    B.build(k)
print(len(fluid2_all.L), 'second-batch fluid lessons built')
