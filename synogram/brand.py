#!/usr/bin/env python3
"""Synogram name and separate app identity, applied at build time."""
import pathlib, re, sys

p = pathlib.Path("Telegram/SourceFiles/core/version.h")
t = p.read_text(encoding="utf-8")
for pattern, repl in (
    (r'(AppName = )"Telegram Desktop"', r'\1"Synogram"'),
    (r'(AppId = )"\{53F49750-6209-4FBF-9CA8-7A333C87D1ED\}"', r'\1"{8C1E7B52-3A94-4D0B-A6F1-5E2D9C4B7A10}"'),
):
    t, n = re.subn(pattern, repl, t)
    if n != 1:
        sys.exit(f"brand.py: pattern not found: {pattern}")
p.write_text(t, encoding="utf-8")
print("brand.py: done")
