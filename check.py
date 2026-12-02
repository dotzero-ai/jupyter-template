#!/usr/bin/env python3
"""Check every .ipynb in this folder: valid JSON, one parameters cell with DATASET and NAME, no outputs, licence header."""
import json
import sys
from pathlib import Path


def problems(path):
    nb = json.loads(path.read_text(encoding="utf-8"))
    cells = nb["cells"]
    src = lambda c: "".join(c["source"]) if isinstance(c["source"], list) else c["source"]
    found = []
    params = [c for c in cells if "parameters" in c["metadata"].get("tags", [])]
    if len(params) != 1:
        found.append(f"expected 1 parameters cell, found {len(params)}")
    else:
        for name in ("DATASET", "NAME"):
            if not any(l.startswith(f"{name} =") for l in src(params[0]).splitlines()):
                found.append(f"parameters cell has no {name}")
    if any(c["cell_type"] == "code" and (c.get("outputs") or c.get("execution_count")) for c in cells):
        found.append("saved outputs or execution counts")
    if not (cells and cells[0]["cell_type"] == "markdown" and "AGPL" in src(cells[0]) and "Copyright 2026" in src(cells[0])):
        found.append("first cell is not the AGPL licence header")
    return found


bad = 0
for p in sorted(Path(__file__).parent.glob("*.ipynb")):
    try:
        found = problems(p)
    except (ValueError, KeyError) as e:
        found = [f"unreadable: {e!r}"]
    print(("FAIL " if found else "ok   ") + p.name, *found, sep="\n  " if found else " ")
    bad += bool(found)
sys.exit(1 if bad else 0)
