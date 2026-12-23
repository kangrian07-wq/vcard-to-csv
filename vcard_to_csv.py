#!/usr/bin/env python3
"""Convert vCard (.vcf) contact exports to CSV.

Phone and mail apps export contacts as .vcf, which spreadsheets cannot
open. This reads one or many cards (vCard 2.1/3.0/4.0 basics, folded
lines, TYPE parameters) and writes name, phones, emails, org, title.
Everything stays on your machine. Standard library only.
"""
import argparse, csv, sys

def unfold(text):
    lines = []
    for raw in text.replace("\r\n", "\n").split("\n"):
        if raw[:1] in (" ", "\t") and lines:
            lines[-1] += raw[1:]
        elif raw.strip():
            lines.append(raw)
    return lines

def parse_cards(text):
    cards, cur = [], None
    for line in unfold(text):
        name, _, value = line.partition(":")
        prop = name.split(";")[0].upper()
        if prop == "BEGIN" and value.upper() == "VCARD":
            cur = {"name": "", "phones": [], "emails": [], "org": "", "title": ""}
        elif prop == "END" and cur is not None:
            cards.append(cur); cur = None
        elif cur is not None:
            v = value.replace("\\,", ",").replace("\\n", " ").strip()
            if prop == "FN": cur["name"] = v
            elif prop == "TEL": cur["phones"].append(v)
            elif prop == "EMAIL": cur["emails"].append(v)
            elif prop == "ORG": cur["org"] = v.split(";")[0]
            elif prop == "TITLE": cur["title"] = v
    return cards

def main(argv=None):
    p = argparse.ArgumentParser(description="Convert .vcf contacts to CSV.")
    p.add_argument("file", help=".vcf file (or - for stdin)")
    p.add_argument("-o", "--output", help="CSV output (default: stdout)")
    a = p.parse_args(argv)
    text = sys.stdin.read() if a.file == "-" else open(a.file, encoding="utf-8", errors="replace").read()
    cards = parse_cards(text)
    out = open(a.output, "w", newline="", encoding="utf-8") if a.output else sys.stdout
    w = csv.writer(out)
    w.writerow(["name", "phone", "email", "org", "title"])
    for c in cards:
        w.writerow([c["name"], "; ".join(c["phones"]), "; ".join(c["emails"]), c["org"], c["title"]])
    if a.output: out.close()
    print(f"{len(cards)} contacts", file=sys.stderr)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
