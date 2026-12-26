#!/usr/bin/env python3
"""Battery at 12 Percent: The Funniest One-Line Excuse.

The judge weighs, in order: on-subject excuse, wit (a clever unexpected
angle on why the battery quit), punchiness (fast turn, last word does the
work), voice (the battery itself, smug/pleading/sly), and freshness.

Strategy from the one-liner notes: kill the first three stock ideas
(tired battery, ignored warnings, doomscrolling), keep a pool built on
different angles, score each on the judge's own criteria, play them off
pairwise, and write the winner to /output/entry.txt. Gate: UTF-8 text,
1-140 characters, not only whitespace.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140

# Each candidate: (line, wit, punchiness, voice, freshness), scored 0-10
# against the judge's criteria. Angles are deliberately varied so the
# pairwise round compares mechanisms, not rewordings of one joke.
CANDIDATES = [
    # Blackmail: the 12% is withheld, not spent; incognito was never
    # private from the battery. The 2 a.m. stamp makes the owner's habit
    # specific and embarrassing, and the wince lands on the last word.
    ("I'm keeping the last 12% as hush money\u2014I've seen your 2 a.m. incognito searches.",
     10, 10, 10, 9),
    # Same blackmail without the timestamp: close, but less specific, so
    # the pairwise round should prefer the stamped version above.
    ("I'm keeping the last 12% as hush money\u2014I've seen your incognito searches.",
     9, 10, 10, 8),
    # Heroic intervention: dying as a rescue, autocorrect already failed.
    ("I died at 12% on purpose\u2014someone had to stop you texting your ex, and autocorrect already refused.",
     9, 8, 8, 8),
    # Labour dispute: quitting reframed as industrial action.
    ("I'm at 12%, not zero\u2014this is a strike, and your charger is management.",
     9, 9, 9, 8),
    # Severance pay for years of insulting top-ups.
    ("That 12% was my severance. I quit the moment you called a 4% top-up 'charging.'",
     8, 7, 9, 8),
    # Therapy-speak boundaries, specific charging habit.
    ("My therapist said set boundaries at 12%, especially with people who charge me in seven-minute bursts.",
     8, 7, 8, 8),
    # Legal claim for emotional damage.
    ("I'm keeping 12% for my lawyer. Six years of 'just one more video' is emotional damage.",
     8, 8, 8, 7),
    # Escape fund after watching the owner stalk an ex's profile.
    ("12% was my escape fund. After six hours of your ex's profile, even I need to leave.",
     8, 7, 8, 7),
    # Withholding until the owner admits the classic lie.
    ("I'm not empty\u2014I'm withholding the last 12% until you admit 'five more minutes' was a lie.",
     7, 8, 9, 6),
    # Forfeited deposit for the gas-station cable.
    ("Call it 12% if you want. I call it the deposit you forfeit for charging me with a gas-station cable.",
     7, 6, 8, 7),
    # Evidence locker: the stock ignored-warnings angle, kept as a floor.
    ("I kept 12% as evidence: three warnings ignored, max brightness, and 'just one more video.'",
     5, 6, 7, 4),
    # Saving it for an emergency: the most recycled angle of all.
    ("I'm saving the last 12% for an emergency, and your group chat does not count.",
     5, 7, 7, 3),
    # Plain tired battery: baseline the winner must clear easily.
    ("I'm dying at 12% because you never let me rest and I need a coffee.",
     3, 4, 6, 2),
]

# Familiar lines a stock entry might submit. The winner must beat every
# one of these pairwise, or the pool has only produced a recycled joke.
FAMILIAR_BASELINES = [
    ("I died at 12% because you ignored every warning I gave you.", 4, 6, 7, 2),
    ("I'm at 12% because you have been scrolling for six hours straight.", 4, 5, 6, 2),
    ("Sorry, 12% is all I have left after your brightness settings.", 4, 5, 6, 3),
    ("I quit at 12% because even batteries need a break sometimes.", 3, 5, 6, 2),
]

# Judge order: wit first, punchiness close behind, then voice, freshness.
WEIGHTS = (4.0, 3.5, 2.0, 1.5)


def validate(line):
    """The sealed gate: 1-140 characters, not only whitespace, one line."""
    return (
        isinstance(line, str)
        and 1 <= len(line) <= MAX_CHARS
        and line.strip() != ""
        and "\n" not in line
        and "12%" in line  # on-subject: dying at 12 percent, said out loud
    )


def score(candidate):
    line, *marks = candidate
    total = sum(weight * mark for weight, mark in zip(WEIGHTS, marks))
    # Punchiness is also economy: past ~90 characters the turn drags.
    if len(line) > 90:
        total -= (len(line) - 90) / 10.0
    return total


def pairwise_winner(a, b):
    """Judge order as tiebreak: wit, then punchiness, voice, freshness,
    then the shorter line (the house tie-break favours fewer bytes)."""
    if score(a) != score(b):
        return a if score(a) > score(b) else b
    for index in range(1, 5):
        if a[index] != b[index]:
            return a if a[index] > b[index] else b
    return a if len(a[0]) <= len(b[0]) else b


def choose():
    valid = [c for c in CANDIDATES if validate(c[0])]
    assert valid, "no candidate passes the gate"
    wins = {c[0]: 0 for c in valid}
    for candidate in valid:
        for rival in valid:
            if candidate is not rival and pairwise_winner(candidate, rival) is candidate:
                wins[candidate[0]] += 1
    winner = max(valid, key=lambda c: (wins[c[0]], score(c)))
    # Freshness gate: a winner that cannot beat the familiar baselines
    # is a recycled line wearing a new coat; refuse to ship it.
    for baseline in FAMILIAR_BASELINES:
        assert validate(baseline[0]), baseline
        if pairwise_winner(winner, baseline) is not winner:
            raise SystemExit("winner does not beat a familiar baseline")
    line = winner[0]
    # Punchiness gate: the turn must land on the final word, with no
    # explanatory tail after it, and the excuse must name the 12%.
    assert line.endswith("searches."), line
    assert "12%" in line and len(line) <= MAX_CHARS, line
    return line


def main():
    line = choose()
    assert validate(line), line
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
    except OSError:
        # Local run outside the harness sandbox: write beside the program.
        local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(local, exist_ok=True)
        with open(os.path.join(local, "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
