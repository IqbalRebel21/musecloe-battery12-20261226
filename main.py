"""Battery-at-12% one-liner entry.

The battery speaks in first person. Each candidate is scored against the
judge's priorities, in order: a funny excuse tied to dying at exactly 12%,
an unexpected specific angle, a fast second turn whose last word lands the
punch, a smug/sly battery voice, and freshness (no stock clusters such as
tired/coffee, ignored warnings, doomscrolling, exes, strikes, severance,
therapists, incognito tabs, alarms, or inboxes).

The winner is written as a single line to entry.txt inside
$MAKEFUN_OUTPUT_DIR, falling back to /output when the variable is absent.
"""

import os

MAX_CHARS = 140
IDEAL_MIN = 110
IDEAL_MAX = 135

# Candidate pool, pairwise-tested. The leading line wins because its 12%
# is not an arbitrary trigger: the battery deliberately kept that reserve
# for the walk home, then the second turn exposes what the owner burned
# the rest on, and the final word delivers the verdict. The runners-up
# lose for named reasons: the actor line's 12% is only a timestamp, the
# chef line leans on a stock resign-as-keeper job metaphor, the strangers
# line ends on an explanation instead of a verdict, and the liar line
# drifts toward the sleep/alarm cluster with a generic closing tag.
CANDIDATES = [
    "I kept 12% for your walk home — you spent the rest filming the "
    "whole fireworks show you'll never watch again, director.",
    "At 12% I plead the fifth: I saw you rehearse 'just woke up' at "
    "2 p.m., actor.",
    "At 12% I resign as keeper of 4,000 screenshots of recipes you'll "
    "die before cooking, chef.",
    "I kept 12% to light your way to bed after you used 88% proving "
    "strangers wrong about a movie you hated.",
    "I saved 12% for the flashlight, since your midnight snack needs "
    "an audience and the fridge light wasn't enough.",
    "I'm dying at 12% before you ask Maps to guide you to the fridge "
    "you open six times a night, explorer.",
    "I'm stopping at 12% because your 'one song' shower concert "
    "already used my youth, and the encore's tomorrow.",
    "At 12% I quit as your alibi: you read her text, typed 'haha,' "
    "then ghosted like a haunted house.",
    "At 12% I quit translating your 'five more minutes' — it's been "
    "three birthdays, liar.",
]

# The strongest excuses make 12% a decision, not a deadline: kept or
# saved for something the owner will actually need. Quit/resign lines
# merely use the number as the moment the battery walks out, so they
# earn less.
RESERVE_FOR_OWNER = ("kept 12% for your", "saved 12% for the")
MERE_WALKOUT = ("quit", "resign", "plead the fifth")

# Concrete, slightly shameful scenes beat generic complaints. The best
# ones accuse the owner of wasting the charge on something they will
# never even revisit, which is why "never watch again" outranks a plain
# named object.
WASTED_CHARGE = ("never watch again", "die before cooking", "movie you hated")
SPECIFIC_SCENES = (
    "fireworks show",
    "screenshots of recipes",
    "shower concert",
    "strangers wrong",
    "just woke up",
    "fridge",
    "midnight snack",
    "five more minutes",
    "ghosted",
)

# A closing vocative turns the last word into a personal verdict earned
# by the scene (filming earns "director"), so the joke ends on the punch
# instead of an explanatory tail. Generic tags earn less than earned ones.
EARNED_VERDICTS = ("director.", "chef.", "explorer.")
GENERIC_VERDICTS = ("actor.", "liar.")

# Stock clusters the judge has seen too often; any hit is heavily fined.
STALE_CLUSTERS = (
    "coffee",
    "tired",
    "warning",
    "doomscroll",
    "your ex",
    "strike",
    "severance",
    "therapist",
    "incognito",
    "tabs",
    "alarm",
    "inbox",
)


def score(candidate):
    """Score one candidate against the judge's criteria, best first.

    Weights follow the judge's order: the 12% excuse first, then wit,
    then punchiness, then voice, with freshness enforced as a fine.
    """
    text = candidate.lower()
    points = 0

    # 1) Excuse: stopping at exactly 12%, ideally as a reserve the
    # battery deliberately kept for the owner rather than a walkout.
    if "12%" not in candidate:
        return -1000
    points += 30
    if any(phrase in text for phrase in RESERVE_FOR_OWNER):
        points += 16
    elif any(word in text for word in MERE_WALKOUT):
        points += 5

    # 2) Wit: an unexpected, specific scene, sharpest when it proves
    # the owner wasted the rest of the charge on something pointless.
    points += 7 * sum(scene in text for scene in SPECIFIC_SCENES)
    points += 9 * sum(waste in text for waste in WASTED_CHARGE)

    # 3) Punchiness: one breath at ideal length, a fast second turn
    # (dash or colon), and an earned verdict as the very last word
    # with no explanatory tail after it.
    length = len(candidate)
    if length > MAX_CHARS:
        return -1000
    if IDEAL_MIN <= length <= IDEAL_MAX:
        points += 10
    elif length >= 95:
        points += 5
    if " — " in candidate or ": " in candidate:
        points += 5
    if candidate.endswith(EARNED_VERDICTS):
        points += 12
    elif candidate.endswith(GENERIC_VERDICTS):
        points += 6

    # 4) Voice: the battery speaks for itself, smug and first-person,
    # accusing the owner directly in the second person.
    if candidate.startswith(("I ", "I'm ")):
        points += 6
    if "you spent" in text or "you used" in text:
        points += 6
    elif " you " in text or " you'll" in text:
        points += 3

    # 5) Freshness: stock clusters are fined hard enough to bury a line.
    points -= 40 * sum(cluster in text for cluster in STALE_CLUSTERS)

    return points


def choose_winner(candidates=CANDIDATES):
    """Return the highest-scoring candidate, earliest winning ties."""
    ranked = sorted(
        enumerate(candidates),
        key=lambda pair: (-score(pair[1]), pair[0]),
    )
    return ranked[0][1]


def output_path():
    """Entry file path: $MAKEFUN_OUTPUT_DIR/entry.txt, else /output."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(directory, exist_ok=True)
    return os.path.join(directory, "entry.txt")


def main():
    entry = choose_winner()
    assert "\n" not in entry, "entry must be a single line"
    assert len(entry) <= MAX_CHARS, "entry exceeds 140 characters"
    assert "12%" in entry, "entry must mention 12%"
    with open(output_path(), "w", encoding="utf-8") as handle:
        handle.write(entry + "\n")


if __name__ == "__main__":
    main()
