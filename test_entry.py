#!/usr/bin/env python3
"""Gate tests for the broken-resolution one-liner entry.

Runs main.py from a temp working directory and checks the produced
line against the competition gate: one funny line, at most 160 chars.
"""
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))


def produce_line():
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(
            [sys.executable, os.path.join(HERE, "main.py")],
            check=True, cwd=tmp, capture_output=True, text=True)
        path = os.path.join(tmp, "output", "entry.txt")
        with open(path, encoding="utf-8") as f:
            return f.read()


def check_gate(line):
    text = line.strip()
    assert text, "entry line is empty"
    assert "\n" not in text, "entry must be a single line"
    assert len(text) <= 160, f"entry is {len(text)} chars, gate is at most 160"
    assert text == line.rstrip("\n"), "no stray surrounding whitespace"
    return text


def main():
    first = check_gate(produce_line())
    second = check_gate(produce_line())
    assert first == second, "entry must be deterministic across runs"
    print(f"OK resolution gate: {len(first)} chars, single line, deterministic")
    print(first)


if __name__ == "__main__":
    main()
