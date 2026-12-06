# The fragment band

A band is a strip of small painted fragments that spells a word. A visitor sees a pattern.
Someone with the key reads the word. It is an art layer, not security: anyone with the key can read it.

## The key (from the Atlas of Echoes Echo Cipher Key)

Number the letters A = 0 to Z = 25. Bands use plain A to Z: accents and tone marks are dropped
(Rántí is painted as RANTI). For each letter:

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
SAND = 01010011 01000001 01001110 01000100. In this series the top trace carries the first
(most significant) bit of each byte, and the bytes run left to right, one letter per segment.

## Bands in show 1

Six works in show 1 carry a band or bus: AE-007, AE-011, AE-014, AE-017, AE-018 and AE-020.
Their words are not listed here, so the bands stay for viewers to read off the paintings.
Stencils at real size are kept in the private studio files.
