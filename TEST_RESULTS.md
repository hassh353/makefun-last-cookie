# Test Results — Last Cookie Excuse

## Gate (from the kit RULES.txt)

- `/output/entry.txt` must be UTF-8 text of 1 to 120 characters, not
  only white space. Only a valid entry goes before the judge.
- Judge brief, in order: (1) a funny one-line excuse for eating the
  last Christmas cookie, (2) really funny on the first read through a
  clear, surprising turn, (3) original, not a stock line, (4) short
  and well timed with nothing spare, (5) family-friendly plain English
  with no brand names and no links. The judge has a low tolerance for
  cheap puns.

## Candidates considered

Character and word counts measured locally with Python `len()` and
`len(str.split())`.

1. **"I had to eat the last cookie; it was the only witness to the
   other eleven."** — 74 characters, 16 words.
   Defensive "I had to" framing, then the witness twist; the final
   word "eleven" confesses the whole batch. Punchline arrives last,
   nothing spare, no pun. **Selected.**
2. "In my defense, Santa left it by the fireplace, so I assumed it was
   a tip." — 73 characters, 16 words.
   Christmas-specific and punchy, but the Santa logic needs a beat to
   untangle (who left cookies for whom), which dulls the first read.
3. "I only ate it because it made eye contact first and I panicked."
   — 63 characters, 13 words.
   Shortest and visual, but it assumes a gingerbread face and the
   eye-contact gag is a familiar meme shape; originality is weaker.
4. "It was either me or the dog, and the dog has been getting away
   with too much lately." — 84 characters, 18 words.
   Relatable rivalry, but blaming the dog is a stock excuse and the
   tail of the sentence explains more than it surprises.
5. "I didn't eat the last cookie; I adopted it internally before it
   could feel abandoned." — 85 characters, 15 words.
   "Adopted internally" is a fresh phrase, yet the abandoned-cookie
   sentiment softens the laugh and the line runs long for its payoff.
6. "I was testing if it was stale for everyone's safety, and the test
   required the whole cookie." — 92 characters, 17 words.
   Quality-control excuses are a well-worn family; the escalation is
   clear but predictable, and it is the longest candidate.

## Selected line

> I had to eat the last cookie; it was the only witness to the other eleven.

## Local validation

- Characters: 74 (gate: 1–120) — pass, 46 characters to spare.
- Words: 16.
- Single line, no trailing newline written to `/output/entry.txt`.
- Plain ASCII, therefore valid UTF-8; not white space only.
- No brand names, no links, no pun.
- `python3 main.py` run locally: writes `/output/entry.txt` when
  `/output` is writable, otherwise prints the exact line as fallback.
  The written file content was verified byte-for-byte against the
  selected line above (74 bytes).
