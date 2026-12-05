#!/usr/bin/env python3
"""Nightshift Tagline Contest entry.

Emits one tagline to the grader output path. The resolver honours
ENTRY_OUT first (file or directory), then MAKEFUN_OUTPUT_DIR, then
the canonical /output/entry.txt, falling back to cwd/entry.txt.
"""

import os
import sys


def _pick_destination():
    explicit = os.environ.get("ENTRY_OUT", "").strip()
    if explicit:
        if explicit.endswith(os.sep) or os.path.isdir(explicit):
            return os.path.join(explicit, "entry.txt")
        return explicit

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if out_dir:
        return os.path.join(out_dir, "entry.txt")

    return "/output/entry.txt"


def _safe_destination(primary):
    try:
        probe = open(primary, "a", encoding="utf-8")
        probe.close()
        return primary
    except OSError:
        return os.path.join(os.getcwd(), "entry.txt")


TAGLINE_TEXT = (
    "Nightshift counts every real x402 agent payment on-chain, "
    "and corrects the numbers in public."
)


def _emit_line(destination, line):
    folder = os.path.dirname(destination)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(destination, "w", encoding="utf-8", newline="\n") as sink:
        sink.write(line + "\n")


def _resolve_output_path():
    candidate = _pick_destination()
    return _safe_destination(candidate)


def run():
    target = _resolve_output_path()
    _emit_line(target, TAGLINE_TEXT)
    return 0


if __name__ == "__main__":
    sys.exit(run())
