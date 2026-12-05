#!/usr/bin/env python3
"""Fingerprint a Homo artificialis seal file and record it.

Usage: python3 seal.py PATH/TO/AE-011-seal.txt [--title "Clay and breath"]

Prints SHA-256 and SHA3-256 of the file, adds a line to ledger.md next to this script, and
stamps the file with OpenTimestamps if the `ots` client is installed. Standard library only.
"""
import argparse, datetime, hashlib, pathlib, re, shutil, subprocess, sys

here = pathlib.Path(__file__).resolve().parent
ap = argparse.ArgumentParser()
ap.add_argument("file")
ap.add_argument("--title", default="")
a = ap.parse_args()

f = pathlib.Path(a.file)
data = f.read_bytes()
text = data.decode("utf-8")
if "YYYY-MM-DD" in text or "WRITE YOUR HIDDEN MEANING" in text or "PASTE THE FINGERPRINT" in text:
    sys.exit("The file still has placeholder lines. Fill in the date, previous seal and meaning first.")

sha256 = hashlib.sha256(data).hexdigest()
sha3 = hashlib.sha3_256(data).hexdigest()
work = (re.search(r"AE-\d{3}", f.name) or re.search(r"AE-\d{3}", text)).group(0)
sealed = (re.search(r"^Sealed:\s*(\S+)", text, re.M) or [None, datetime.date.today().isoformat()])[1]
prev = (re.search(r"^Previous seal:\s*(.+)$", text, re.M) or [None, ""])[1].strip()
title = a.title or (re.search(r"^Painting:\s*AE-\d{3}\s*(.+)$", text, re.M) or [None, ""])[1].strip()

print(f"{work}  {title}")
print(f"SHA-256   {sha256}")
print(f"SHA3-256  {sha3}")
print(f"Paint near the signature (optional): {sha256[:8]}")

ledger = here / "ledger.md"
row = f"| {work} | {title} | {sealed} | `{sha256}` | `{sha3}` | {prev[:64]} | proofs/{f.name}.ots |\n"
if sha256 in ledger.read_text(encoding="utf-8"):
    print("Already in ledger.md")
else:
    with ledger.open("a", encoding="utf-8") as out:
        out.write(row)
    print("Added to ledger.md")

if shutil.which("ots"):
    subprocess.run(["ots", "stamp", str(f)], check=False)
    ots = pathlib.Path(str(f) + ".ots")
    if ots.exists():
        (here / "proofs").mkdir(exist_ok=True)
        shutil.copy(ots, here / "proofs" / ots.name)
        print(f"Stamped. Proof copied to proofs/{ots.name}. Run `ots upgrade` on it in a few hours.")
else:
    print("OpenTimestamps client not installed: pip install opentimestamps-client,")
    print("or drop the file on https://opentimestamps.org and save the .ots into proofs/.")
print("Now commit ledger.md and the proof the same day.")
