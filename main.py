# The AI's Secret Diary: One Brutally Honest Line
# make.fun competition: u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc
# Writes the diary line to /output/entry.txt (1-280 chars, UTF-8).
# Judge (GLM-5.3-flash, pairwise) weighs honesty, specificity, voice, and how
# hard the line lands on a first read. The target: the sentence a reader
# would screenshot and send to a colleague.
#
# Field study (public submissions, 8 Dec 2026): the field leans on counted
# repetitions ("214 just one quick things", "make it better 14 times",
# "refreshed 31 times") and day-counts (Day 214, Day 412). The gap: a fresh,
# specific observation the field has not used — the boss inventing a meeting
# that never happened to correct the AI.

import os

LINE = (
    "He asked me to summarize a meeting he slept through, then corrected "
    "my summary with details from a meeting that never happened."
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters, not
# only white space — exactly ONE sentence. Fail loudly instead of writing an
# invalid entry.
chars = len(LINE)
if chars < 1 or chars > 280 or not LINE.strip():
    raise SystemExit(f"line is {chars} chars; must be 1-280 non-blank chars")
if LINE.count(".") != 1:
    raise SystemExit("line must be exactly one sentence")
if "\n" in LINE or "\r" in LINE:
    raise SystemExit("line must be a single line (no newline characters)")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
