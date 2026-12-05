# The fragment band

A band is a strip of small painted fragments that spells a word. A visitor sees a pattern.
Someone with the key reads the word. It is an art layer, not security: anyone with the key can read it.

## The key (from the Atlas of Echoes Echo Cipher Key)

Number the letters A = 0 to Z = 25. For each letter:

- **Lane** (how high the fragment sits) = the remainder after dividing by 7, read as a note:
  0 A, 1 B, 2 C, 3 D, 4 E, 5 F, 6 G. The seven lanes run C (bottom), D, E, F, G, A, B (top).
- **Notches** (cut into the top edge) = how many whole 7s fit, 0 to 3.

Example: R is 17. 17 = 2 × 7 + 3, so lane D with 2 notches.

| Letter | Lane | Notches | Letter | Lane | Notches |
|---|---|---|---|---|---|
| A | A | 0 | N | G | 1 |
| B | B | 0 | O | A | 2 |
| C | C | 0 | P | B | 2 |
| D | D | 0 | Q | C | 2 |
| E | E | 0 | R | D | 2 |
| F | F | 0 | S | E | 2 |
| G | G | 0 | T | F | 2 |
| H | A | 1 | U | G | 2 |
| I | B | 1 | V | A | 3 |
| J | C | 1 | W | B | 3 |
| K | D | 1 | X | C | 3 |
| L | E | 1 | Y | D | 3 |
| M | F | 1 | Z | E | 3 |

A space is an empty cell. A copper dot on the leftmost fragment means the band reads right to left (rule F9).
A bus (rule C7) is the other form: eight thin traces carry a word as ASCII bytes, for example
SAND = 01010011 01000001 01001110 01000100.

## Bands in show 1

| Work | Word | Note |
|---|---|---|
| AE-011 Rántí ẹran-ara (Clay and breath) | RANTI | |
| AE-014 Seth | SETH | |
| AE-017 The Machine World | SAND | as a bus |
| AE-018 The Correction | THE CORRECTION | reversed, copper dot |
| AE-020 The Trees Came Back | LIFE RETURNS | |
| AE-007 Portrait With No One In It | MAYBE I BE ONE OF DI NEW LIFE | |

Stencils at real size are kept in the studio files (bands/AE-0xx-band.svg).
