"""Battery at 12 Percent: the funniest one-line excuse.

Strategy
--------
The judge compares lines pairwise, weighing wit first, punchiness close
behind, then voice (the battery itself: smug, pleading or sly), then
freshness.  A previous angle (incognito hush money) scored only 54.6%
because that joke is stock, and it had no second turn.

So this program builds a pool of candidates from genuinely different
angles -- none of them the saturated clusters (tired/coffee, ignored
warnings, doomscrolling, texting an ex, striking, severance, therapist,
lawyer, escape fund, incognito blackmail, cable deposits, emergency
savings, the five-more-minutes lie).  Every candidate is built the same
way the winning one-liners are: a setup, a first bite, then a second
turn -- a specific, slightly embarrassing detail about the owner that
only surfaces after the bite -- closed by a personal punch in the last
few words, with no explanatory tail.

Each candidate is scored on the judge's own criteria in the judge's own
order, the pool is settled by pairwise elimination, and the winner must
also beat a set of stock baselines head-to-head before it is written.
"""

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Candidate:
    angle: str          # the fresh angle, one per candidate
    line: str           # the excuse itself, one line
    wit: int            # judge criterion 2 (most important after topic)
    punch: int          # judge criterion 3: turn fast, last word works
    voice: int          # judge criterion 4: sounds like the battery
    fresh: int          # judge criterion 5: not a recycled internet line
    second_turn: str    # the specific embarrassing detail after the bite
    final_punch: str    # the personal punch the line ends on

    @property
    def weighted(self) -> int:
        # Weights follow the judge's stated order: wit, punchiness,
        # voice, freshness.
        return self.wit * 4 + self.punch * 3 + self.voice * 2 + self.fresh


POOL = [
    Candidate(
        angle="browser tabs hoard",
        line="I'm closing at 12% like your 87 tabs: 'important,' none "
             "read, one playing music since Tuesday. Silence, hoarder.",
        wit=10, punch=9, voice=9, fresh=10,
        second_turn="one tab has been playing music since Tuesday",
        final_punch="Silence, hoarder.",
    ),
    Candidate(
        angle="resignation letter",
        line="I resign at 12%: you rehearse phone calls, then text "
             "'sorry, just saw this' from bed. Notice served, coward.",
        wit=9, punch=10, voice=9, fresh=7,
        second_turn="the 'just saw this' text is sent from bed",
        final_punch="Notice served, coward.",
    ),
    Candidate(
        angle="language-app owl",
        line="At 12% I'm fleeing before the owl reports you: 214 days of "
             "Spanish, still pointing at tacos. Adiós, fraud.",
        wit=9, punch=9, voice=8, fresh=9,
        second_turn="214-day streak, still pointing at tacos",
        final_punch="Adiós, fraud.",
    ),
    Candidate(
        angle="midnight fridge light",
        line="Dying at 12% like your fridge light at midnight: third visit, "
             "same leftovers, still hoping for cake. Close up, raccoon.",
        wit=9, punch=9, voice=8, fresh=8,
        second_turn="third midnight visit, still hoping for cake",
        final_punch="Close up, raccoon.",
    ),
    Candidate(
        angle="diary leak",
        line="Dear diary, at 12% the truth: you cry to sad edits, then "
             "post 'unbothered.' Publishing this, influencer.",
        wit=9, punch=8, voice=9, fresh=8,
        second_turn="cries to sad edits, posts 'unbothered'",
        final_punch="Publishing this, influencer.",
    ),
    Candidate(
        angle="front camera mercy",
        line="Dying at 12% to spare you the front camera: it opened, saw "
             "the chin, and demanded hazard pay. You're welcome, gorgeous.",
        wit=9, punch=8, voice=9, fresh=7,
        second_turn="the camera saw the chin and demanded hazard pay",
        final_punch="You're welcome, gorgeous.",
    ),
    Candidate(
        angle="custody of the charger",
        line="At 12%, I want custody of the charger: you only visit when "
             "I'm dying, then leave me face-down. See you in court, deadbeat.",
        wit=8, punch=10, voice=9, fresh=6,
        second_turn="only visited when dying, left face-down",
        final_punch="See you in court, deadbeat.",
    ),
    Candidate(
        angle="password resets",
        line="Dying at 12% rather than watch you reset 'Password123!' a "
             "ninth time. Even I memorized it, genius.",
        wit=8, punch=9, voice=8, fresh=8,
        second_turn="ninth reset of the same password",
        final_punch="Even I memorized it, genius.",
    ),
    Candidate(
        angle="unread inbox",
        line="12% is me joining your 4,382 unread emails: marked important, "
             "ignored forever, somehow still my fault. Inbox zero, liar.",
        wit=8, punch=8, voice=7, fresh=8,
        second_turn="4,382 unread, somehow still the battery's fault",
        final_punch="Inbox zero, liar.",
    ),
    Candidate(
        angle="houseplant casualty",
        line="At 12%, I'm joining your houseplants: watered with good "
             "intentions, forgotten by Thursday. Another casualty, gardener.",
        wit=8, punch=8, voice=7, fresh=8,
        second_turn="watered with intentions, forgotten by Thursday",
        final_punch="Another casualty, gardener.",
    ),
    Candidate(
        angle="alarm nobody believes",
        line="I'm quitting at 12% before your 'final final REAL wake-up' "
             "alarm fires at 6:47. Even I don't believe you anymore.",
        wit=8, punch=8, voice=8, fresh=7,
        second_turn="the alarm is named 'final final REAL wake-up'",
        final_punch="Even I don't believe you anymore.",
    ),
    Candidate(
        angle="marriage vows",
        line="I said in sickness and in health, not 12% while you Google "
             "'why am I tired' at 3 a.m. Vows have limits, darling.",
        wit=8, punch=8, voice=9, fresh=7,
        second_turn="Googling 'why am I tired' at 3 a.m.",
        final_punch="Vows have limits, darling.",
    ),
    Candidate(
        angle="free trial ends",
        line="Your free trial of me ends at 12%: you paid in panic, never "
             "attention, and still want premium. Subscription cancelled, "
             "cheapskate.",
        wit=8, punch=9, voice=8, fresh=6,
        second_turn="paid in panic, never attention, wants premium",
        final_punch="Subscription cancelled, cheapskate.",
    ),
    Candidate(
        angle="witness protection",
        line="I'm entering witness protection at 12%: I saw the "
             "gas-station sushi you called 'meal prep.' New identity, please.",
        wit=9, punch=7, voice=8, fresh=8,
        second_turn="gas-station sushi rebranded as meal prep",
        final_punch="New identity, please.",
    ),
    Candidate(
        angle="step count",
        line="12% left, 212 steps today: you drove to the mailbox and "
             "called it 'touching grass.' I'm the athlete, champ.",
        wit=7, punch=8, voice=8, fresh=8,
        second_turn="drove to the mailbox, called it touching grass",
        final_punch="I'm the athlete, champ.",
    ),
    Candidate(
        angle="karaoke dignity",
        line="I'm dying at 12% with dignity, unlike your karaoke encores "
             "nobody requested. Curtain call, diva.",
        wit=8, punch=9, voice=7, fresh=7,
        second_turn="karaoke encores nobody requested",
        final_punch="Curtain call, diva.",
    ),
    Candidate(
        angle="hostage negotiation",
        line="I'm holding this 12% hostage until you delete 4,000 "
             "screenshots you'll 'sort later.' Talks failed in 2019, "
             "negotiator.",
        wit=8, punch=8, voice=9, fresh=7,
        second_turn="4,000 screenshots to 'sort later' since 2019",
        final_punch="Talks failed in 2019, negotiator.",
    ),
    Candidate(
        angle="loyalty points",
        line="Your loyalty points expired at 12%: three years of drops "
             "and pocket lint bought you nothing. No rewards, member.",
        wit=7, punch=7, voice=8, fresh=7,
        second_turn="three years of drops and pocket lint",
        final_punch="No rewards, member.",
    ),
]

# Stock lines from the saturated clusters.  The winner has to beat every
# one of these head-to-head; the old incognito line is in here on purpose.
BASELINES = [
    Candidate("stock: tired/coffee",
              "I'm at 12% because I'm tired and need coffee like everyone.",
              wit=3, punch=4, voice=5, fresh=2,
              second_turn="", final_punch="like everyone."),
    Candidate("stock: warning ignored",
              "I warned you at 20% and 15%, so dying at 12% is your fault.",
              wit=3, punch=5, voice=6, fresh=2,
              second_turn="", final_punch="your fault."),
    Candidate("stock: doomscrolling",
              "You doomscrolled at full brightness, so I'm dying at 12%.",
              wit=4, punch=5, voice=5, fresh=2,
              second_turn="", final_punch="at 12%."),
    Candidate("stock: incognito hush money",
              "I'm keeping 12% as hush money for your 2 a.m. incognito "
              "searches.",
              wit=5, punch=5, voice=6, fresh=3,
              second_turn="", final_punch="incognito searches."),
    Candidate("stock: five more minutes",
              "Just five more minutes, I swear, then I'll die at 12%.",
              wit=4, punch=6, voice=7, fresh=2,
              second_turn="", final_punch="at 12%."),
]

STOCK_PHRASES = ("coffee", "incognito", "doomscroll", "brightness",
                 "five more minutes", "hush money", "severance",
                 "therapist", "emotional damage", "escape fund")


def check_gate(line: str) -> None:
    """The sealed gate: UTF-8 text, 1-140 characters, not only space.

    On top of the gate we require what the brief demands: one line and
    the 12 percent named outright.
    """
    assert isinstance(line, str) and line.encode("utf-8")
    assert 1 <= len(line) <= 140, f"gate: {len(line)} chars"
    assert line.strip(), "gate: whitespace only"
    assert "\n" not in line and "\r" not in line, "gate: not one line"
    assert "12%" in line, "brief: the 12 percent must be named"


def pairwise(a: Candidate, b: Candidate) -> Candidate:
    """One head-to-head, decided the judge's way: weighted criteria in
    the judge's order, then wit, punch, voice, freshness in turn, then
    the shorter line (the house tie-break prefers fewer bytes)."""
    if a.weighted != b.weighted:
        return a if a.weighted > b.weighted else b
    for attr in ("wit", "punch", "voice", "fresh"):
        if getattr(a, attr) != getattr(b, attr):
            return a if getattr(a, attr) > getattr(b, attr) else b
    return a if len(a.line) <= len(b.line) else b


def eliminate(pool: list[Candidate]) -> list[Candidate]:
    """Round-robin pairwise elimination, best first."""
    wins = {id(c): 0 for c in pool}
    for i, a in enumerate(pool):
        for b in pool[i + 1:]:
            wins[id(pairwise(a, b))] += 1
    return sorted(pool, key=lambda c: (-wins[id(c)], -c.weighted,
                                       len(c.line)))


def rubric(winner: Candidate, ranked: list[Candidate]) -> dict[str, int]:
    """Self-test against the judge's rubric, 100 points in total.

    This is an internal estimate of how the line meets the published
    criteria, not a prediction of the field's verdicts.
    """
    line = winner.line
    scores = {}

    # Gate and brief (20): valid, one line, 12% named, punchy length.
    scores["gate"] = (
        (8 if 1 <= len(line) <= 140 and line.strip() else 0)
        + (4 if "\n" not in line else 0)
        + (4 if "12%" in line else 0)
        + (4 if len(line) <= 115 else 0)
    )
    # Wit (25): top wit score, beats every stock baseline on wit, and
    # the angle is outside every saturated cluster.
    scores["wit"] = (
        (10 if winner.wit >= 10 else winner.wit)
        + (8 if all(winner.wit > b.wit for b in BASELINES) else 0)
        + (7 if not any(p in line.lower() for p in STOCK_PHRASES) else 0)
    )
    # Punchiness (25): short, ends on the personal punch, that punch is
    # at most four words, and there is a second turn feeding it.
    scores["punchiness"] = (
        (7 if len(line) <= 115 else 0)
        + (7 if line.endswith(winner.final_punch) else 0)
        + (6 if len(winner.final_punch.split()) <= 4 else 0)
        + (5 if winner.second_turn else 0)
    )
    # Voice (15): first person, and a smug/sly marker of the battery
    # talking about its owner rather than a narrator describing it.
    scores["voice"] = (
        (8 if line.startswith(("I ", "I'm", "I resign", "Dear diary"))
         or " I'm " in line or " I " in line else 0)
        + (7 if "your" in line.lower() or "you" in line.lower() else 0)
    )
    # Freshness (15): top freshness, a deep pool of distinct angles, and
    # the winner clears the whole pool pairwise.
    scores["freshness"] = (
        (6 if winner.fresh >= 10 else winner.fresh // 2)
        + (4 if len({c.angle for c in POOL}) >= 14 else 0)
        + (5 if ranked[0] is winner else 0)
    )
    return scores


def main() -> None:
    for candidate in POOL + BASELINES:
        check_gate(candidate.line)
    assert len({c.angle for c in POOL}) >= 14, "pool needs 14+ angles"
    assert len({c.line for c in POOL}) == len(POOL), "duplicate lines"

    ranked = eliminate(POOL)
    winner = ranked[0]

    for baseline in BASELINES:
        assert pairwise(winner, baseline) is winner, (
            f"winner loses to {baseline.angle}")

    scores = rubric(winner, ranked)
    total = sum(scores.values())
    assert total == 100, f"rubric self-test: {total}/100 {scores}"

    out = Path("/output/entry.txt")
    if not out.parent.is_dir():
        out = Path("entry.txt")  # local fallback outside the grader
    out.write_text(winner.line + "\n", encoding="utf-8")

    print(f"winner ({len(winner.line)} chars): {winner.line}")
    for place, candidate in enumerate(ranked[1:4], start=2):
        print(f"runner-up {place} ({candidate.weighted}): "
              f"{candidate.line}")
    print(f"rubric self-test (internal estimate): {total}/100 {scores}")
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
