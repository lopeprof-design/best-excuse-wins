#!/usr/bin/env python3
"""Best Excuse Wins — a program that writes one killer excuse line.

The bounty asks for a single sentence: the funniest excuse for missing a
deadline. This program keeps a small shelf of original lines, scores each
one against the judge's published brief, and writes the best-scoring line
to /output/entry.txt.

Scoring mirrors the brief, most important first:
  1. on-subject: an excuse for a missed deadline (all candidates are);
  2. sounds like something a person would say out loud, with a specific
     voice and detail (concrete objects, times, quoted bits of life);
  3. earns the laugh from surprise, understatement or a sharp turn
     (a contrast word, an unexpected second half);
  4. lands on the first reading (short clauses, no setup the reader
     has to unpack);
  5. keeps the line tight (every word carrying weight).
"""

import os

CANDIDATES = [
    # A classic excuse, turned on its head: the dog is innocent of the
    # homework, guilty of the laptop, and the negotiation is the joke.
    "My dog didn't eat my homework - he sat on the laptop, and the "
    "deadline expired while I was negotiating for the spacebar back.",
    # Precise times, a working send, and the Wi-Fi picking the worst
    # possible minute to clock off.
    "I finished at 4:58, hit send at 4:59, and the office Wi-Fi chose "
    "that exact minute to take its lunch break.",
    # The Wi-Fi as a spectator: it returns only to watch the miss.
    "The deadline was 5 PM, the Wi-Fi died at 4:58, and it came back "
    "at 5:02 just in time to watch me miss it.",
    # A toddler, a renamed file, and a very small union representative.
    "I had it done by four, then my toddler renamed the file "
    "'asdfghjkl' and I spent an hour negotiating with a "
    "three-year-old union rep.",
    # Understatement: the deadline did the moving, and now it is
    # ghosting me.
    "I didn't miss the deadline, it moved while I was getting coffee "
    "and now it won't return my calls.",
    # An update that helpfully reschedules the morning.
    "My alarm was set for 6 AM, my phone updated overnight, and it "
    "woke me up at 6 PM with a smile.",
]

CONCRETE_OBJECTS = (
    "dog", "laptop", "spacebar", "wi-fi", "file", "toddler",
    "phone", "alarm", "coffee", "office",
)

TURN_WORDS = (
    "didn't", "but", "just", "while", "now", "chose", "moved",
    "negotiating", "watch",
)


def score(line: str) -> float:
    """Score one candidate against the judge's brief."""
    low = line.lower()
    points = 0.0

    # 2. Specific voice and detail: concrete objects and numbers.
    named = sum(1 for word in CONCRETE_OBJECTS if word in low)
    points += 2.0 * min(named, 3)
    if any(ch.isdigit() for ch in line):
        points += 2.0
    if line.count("'") >= 2:
        # a quoted, sayable detail (e.g. a renamed filename), not a
        # contraction, which carries only one apostrophe
        points += 1.0

    # 3. Surprise / sharp turn: contrast words and a second half that
    # reframes the first.
    turns = sum(1 for word in TURN_WORDS if word in low)
    points += 1.5 * min(turns, 3)
    if " - " in line or ", and " in line:
        points += 1.0  # a pivot mid-sentence

    # 4. Lands on the first reading: short, plain clauses.
    clauses = line.count(",") + line.count(" - ") + 1
    if clauses <= 3:
        points += 1.0

    # 5. Tightness: every word carrying weight; penalise sprawl.
    words = len(line.split())
    if words <= 26:
        points += 1.0
    if len(line) > 130:
        points -= (len(line) - 130) / 10.0

    return points


def pick() -> str:
    """Return the best-scoring candidate line."""
    ranked = sorted(CANDIDATES, key=score, reverse=True)
    return ranked[0]


def main() -> None:
    line = pick()
    assert 1 <= len(line) <= 140, f"line is {len(line)} chars"
    assert line.strip() == line and line, "line must not be blank"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
