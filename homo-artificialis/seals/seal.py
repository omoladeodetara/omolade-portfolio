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

if data.startswith(b"\xef\xbb\xbf") or b"\r" in data:
    sys.exit("Save the file as UTF-8 with LF line endings and no BOM before sealing.")
lines = [l for l in text.splitlines() if l.strip()]
salt = re.fullmatch(r"Salt:[ \t]*(.+?)[ \t]*", lines[-1]) if lines else None
if not salt or len(re.sub(r"\s", "", salt.group(1))) < 24:
    sys.exit("The last line must be the Salt line from the studio file (at least 24 characters). It stops guessing.")

sha256 = hashlib.sha256(data).hexdigest()
sha3 = hashlib.sha3_256(data).hexdigest()
m = re.search(r"AE-\d{3}", f.name) or re.search(r"AE-\d{3}", text)
if not m:
    sys.exit("No AE number found in the file name or the Painting line.")
work = m.group(0)
# [ \t] only, so a blank field can never swallow the next line (the private meaning).
ms = re.search(r"^Sealed:[ \t]*(\d{4}-\d{2}-\d{2})[ \t]*$", text, re.M)
if not ms:
    sys.exit("The Sealed line must be a date in YYYY-MM-DD form.")
sealed = ms.group(1)
prev = (re.search(r"^Previous seal:[ \t]*([^\n]*)$", text, re.M) or [None, ""])[1].strip()
if not (re.fullmatch(r"[0-9a-f]{64}", prev) or prev in ("none", "none (first link in the chain)")):
    sys.exit("Previous seal must be a 64-character fingerprint or 'none (first link in the chain)'.")
title = a.title or (re.search(r"^Painting:[ \t]*AE-\d{3}[ \t]*([^\n]*)$", text, re.M) or [None, ""])[1].strip()

print(f"{work}  {title}")
print(f"SHA-256   {sha256}")
print(f"SHA3-256  {sha3}")
print(f"Paint near the signature (optional): {sha256[:8]}")

if shutil.which("ots"):
    ots = pathlib.Path(str(f) + ".ots")
    if ots.exists():
        sys.exit(f"{ots.name} already exists beside the file. Move it away and run again, so an old proof is never reused.")
    r = subprocess.run(["ots", "stamp", str(f)], check=False)
    if r.returncode != 0 or not ots.exists():
        sys.exit("OpenTimestamps stamping failed. Nothing was copied. Try again or use https://opentimestamps.org.")
    else:
        (here / "proofs").mkdir(exist_ok=True)
        shutil.copy(ots, here / "proofs" / ots.name)
        print(f"Stamped. Proof copied to proofs/{ots.name}. Run `ots upgrade` on it in a few hours.")
else:
    print("OpenTimestamps client not installed: pip install opentimestamps-client,")
    print("or drop the file on https://opentimestamps.org and save the .ots into proofs/.")
ledger = here / "ledger.md"
row = f"| {work} | {title} | {sealed} | `{sha256}` | `{sha3}` | {prev[:64]} | proofs/{f.name}.ots |\n"
if sha256 in ledger.read_text(encoding="utf-8"):
    print("Already in ledger.md")
else:
    with ledger.open("a", encoding="utf-8") as out:
        out.write(row)
    print("Added to ledger.md")

print("Now commit ledger.md and the proof the same day.")
