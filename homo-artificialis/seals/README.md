# Seals

Each painting can carry a **seal**: a 64-character fingerprint of a short text file in which the
artist writes what the painting means. The text stays private. The fingerprint is public.

## What it is, in plain words

- **A hash, not encryption.** SHA-256 turns any text into 64 characters. Nothing can turn the
  64 characters back into the text. All anyone can do is take a text and check whether it gives
  the same fingerprint. It is not RSA and holds no key.
- **One letter changes everything.** Change one letter, or one space, and the fingerprint is
  completely different. So the meaning cannot be edited later without it showing.
- **Always 64 characters**, however long the meaning and however many paintings come before.
- **The salt line** is the last line of each file: random words and characters, already filled in.
  It stops guessing. Without it, someone could try likely sentences ("It's about God") until one
  matched. Never edit it, and keep it in the file.
- **The chain.** Each file quotes the fingerprint of the seal made before it, so the seals form a
  chain in the order the paintings were sealed. Nothing can be slipped in later.
- **A second fingerprint (SHA3-256)** is made at the same time. SHA-3 is built differently from
  SHA-256, so a flaw found in one in the far future is very unlikely to affect the other.
  Both are recorded; the canvas and label carry only SHA-256.
- **Quantum computers** threaten RSA and elliptic curves, not hashes like these. The best known
  quantum attack only reduces SHA-256 to about 128-bit strength, still far out of reach.

## Why hide the meaning

It is a choice, not a requirement. The reasons for a seal in this series: viewers bring their own
reading; each painting keeps a small sealed relic for whoever comes after, which is the story of the
show; and the artist can open the seals together as an event later. The chain and the public dates
prove nothing was changed in between. If a meaning should be known now, put it on the label instead.

## Where the seal goes

| Place | What |
|---|---|
| Back of the canvas (stretcher bar, pencil or archival ink) | full SHA-256, 64 characters |
| Wall label, catalogue, Atlas page | full SHA-256 |
| Front of the canvas, near the signature (optional) | first 8 characters only |
| This repository, [ledger.md](ledger.md) | SHA-256, SHA3-256, date, previous seal |
| [proofs/](proofs/) | the OpenTimestamps proof (.ots) |

The first 8 characters are only a pointer for finding the record. They prove nothing on their own:
a fake text with the same first 8 can be made on a laptop in hours. The full 64 cannot be faked.

## How to seal a painting

1. Open the painting's seal file (kept privately, never in this repository). Write the date, the
   previous seal (or "none (first link in the chain)") and the meaning. Do not touch the Salt line.
2. Save it as plain UTF-8 text with LF line endings and no BOM, and never edit or re-save it
   again. Opening and saving it in another editor can change invisible bytes and break the seal.
3. Run `python3 seal.py AE-011-seal.txt`. It prints both fingerprints, writes the ledger line and,
   if the OpenTimestamps client is installed (`pip install opentimestamps-client`), stamps the file.
4. Copy the `.ots` file it makes into `proofs/` in this repository.
5. Commit and push the ledger line and the `.ots` file the same day. The commit is a public copy
   that is hard to lose; the date proof is the OpenTimestamps record (git dates alone can be set
   by hand, so they don't prove anything on their own).
6. Write the full SHA-256 on the back of the canvas and give it to the label.
7. Keep two private copies of the seal file in different places. Losing it means the meaning can
   never be proven.

A few hours after stamping, run `ots upgrade proofs/AE-011-seal.txt.ots` and commit again. That
completes the proof. Without the client, the free site https://opentimestamps.org does the same in
the browser: drop the file, download the .ots. The site only sees the fingerprint, never the text.

## How anyone checks a seal, once opened

1. Get the opened seal file from the artist.
2. `shasum -a 256 AE-011-seal.txt` (Mac or Linux) or `certutil -hashfile AE-011-seal.txt SHA256`
   (Windows). It must match the ledger and the back of the canvas.
3. `ots verify proofs/AE-011-seal.txt.ots -f AE-011-seal.txt` shows the date the file existed by.

## Never commit

The seal text files themselves. When a meaning is opened, show the file directly; it never needs to be in this repository. The repository's `.gitignore` hides
`*-seal.txt` files from `git add`, but `git add -f` would still add one, so check `git status`
before every commit.
