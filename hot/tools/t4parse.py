"""Parse a Type IV fluid-specific HOT table (and its Adj table) from `pdftotext -layout` text.

Usage: python3 -I t4parse.py LAYOUT.txt "TABLE 38: " "TABLE ADJ-38: " OUT.json
Rows are read line by line: each line holding a concentration (100/0, 75/25, 50/50)
carries that row's cells, left to right in FAA column order. The OAT band of each
row comes from the OAT labels in the same block, in order.
"""
import json, re, sys

src = open(sys.argv[1], encoding="utf-8").read()
COLS = ["FZFG", "SN_FZFG", "VLSN", "LSN", "MSN", "FZDZ", "LFZRA", "MSN_RA", "RCSW"]
VAL = re.compile(r"(\d+:\d{2}) - (\d+:\d{2})(10)?|N/A")
CONC = re.compile(r"\b(100/0|75/25|50/50)\b")
BAND = re.compile(r"(-?\d+(?:\.\d)? °C and above|below -?\d+(?:\.\d)? to -?\d+(?:\.\d)? °C)")
BANDF = re.compile(r"\((-?\d+ °F and above|below -?\d+ to -?\d+ °F)\)")


def rng(lbl):
    m = re.match(r"(-?[\d.]+) °C and above", lbl)
    if m:
        return [float(m.group(1)), None]
    m = re.match(r"below (-?[\d.]+) to (-?[\d.]+) °C", lbl)
    return [float(m.group(2)), float(m.group(1))]


def block(head):
    p = src.index(head)
    e = src.index("\nNOTES", p)
    b = src[p:e]
    return b[b.index("Pellets4,5"):]  # skip the header


def parse(head):
    b = block(head)
    bands = BAND.findall(b)
    bandsF = BANDF.findall(b)
    assert len(bands) == len(bandsF), (bands, bandsF)
    rows, bi, seen = [], -1, set()
    for line in b.split("\n"):
        m = CONC.search(line)
        if not m:
            continue
        conc = m.group(1)
        if conc == "100/0":
            bi += 1
        vals = []
        for v in VAL.finditer(line[m.end():]):
            if v.group(0) == "N/A":
                vals.append("N/A")
            else:
                vals.append([v.group(1), v.group(2)] + ([v.group(3)] if v.group(3) else []))
        rest = VAL.sub("", line[m.end():]).strip()
        rest = re.sub(r"CAUTION:|No holdover time|guidelines exist", "", rest).strip()
        assert not rest, (head, conc, rest)
        rows.append({"oat": bands[bi], "oatF": bandsF[bi], "range": rng(bands[bi]), "conc": conc,
                     "cells": dict(zip(COLS, vals))})
    assert bi == len(bands) - 1, (head, bi, bands)
    return rows


if __name__ == "__main__":
    std = parse(sys.argv[2])
    adj = parse(sys.argv[3])
    json.dump({"std": std, "adj": adj}, open(sys.argv[4], "w"), ensure_ascii=False, indent=1)
    for r in std:
        print(r["oat"], r["conc"], len(r["cells"]))
