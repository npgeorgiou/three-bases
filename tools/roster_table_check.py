#!/usr/bin/env python3
"""Checks the seven answers (factions/roster/answers.tsv, step 8.1) and the game plans (plans.tsv, step 8.2).

Each answer cell ends with the faction's concepts it stands on, in brackets: "kills a front unit [destroy,sacrifice]".
"cares" holds one of the game's own things, with no brackets. The checks:
- every faction of work/kernel_factions.tsv has all seven answers, and no other faction is in the table;
- every concept named exists and is one of the faction's concepts (its kernel and the concepts handed to it);
- the blind spot names a concept, and none of the faction's concepts is that concept;
- each answer (all but "cares") differs from every other faction's: other words and another set of concepts;
- "cares" is one of the game's own things;
- no words that break the game's rules (the text outside the brackets).
The plans: every faction has every column filled; its jobs (take, hold, remove) are three different synergies of the
faction (work/synergies.tsv, written "a+b"), none of them two stats only (a buff is no synergy); each column's words
differ from every other faction's; no words that break the game's rules. Each plan's numbers stay within what the
board holds in real games (factions/roster/work/moments/<set>.tsv, the best of the two sets in that round): front
cells filled, bases held and cards in hand in the round it is strong from (strong_from), and the supply of a lane with
units in the round its key cards are played (key_round), which must pay for them (key_cost). That supply is the
supply all lanes gave at round start times 3, divided by the lanes with a unit.
Prints one line per failure and FAIL, or PASS.
Usage: python3 tools/roster_table_check.py
"""
import csv, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROSTER = os.path.join(ROOT, "factions", "roster")
ANSWERS = ["wins", "front", "back", "between", "holds", "blind"]
GAME_THINGS = {
    "dots and front cells", "rows", "columns", "lanes", "bases changing owner", "the camp", "unit size",
    "supply", "carry-over", "round start", "round end", "who starts the round", "one action per turn", "passing",
    "moving", "reach", "strikes and fixed damage", "shields", "draws", "the hand", "the deck", "the discard pile",
    "immobile",
}
# Words for things the game doesn't have (game-rules-for-designers.md, 1b).
BAD_WORDS = [
    "move first", "moves first", "strike first", "strikes first", "first strike", "placed at round end",
    "place at round end", "places at round end", "enemy player", "hero", "nexus", "life total", "health",
    "mana", "graveyard", "tribe", "random", "instant", "on the enemy's turn", "block", "strikes back",
    "strike back", "attacks another lane", "attack another lane", "hits another lane", "enemy unit to another lane",
    "enemy unit into another lane", "enemy units to another lane", "enemy units into another lane",
]
PLAN_TEXT = ["wins", "setup", "strong", "weak", "enemy", "answer", "walk"]
JOBS = ["take", "hold", "remove"]
# plan numbers, each checked against the board at round end in real games (the row of the sets' files)
PLAN_NUMBERS = {"front": "front cells filled", "bases": "bases held at round end", "hand": "cards in hand at round end"}

STATS = {"attack_gain", "defence_gain", "stat_gain", "buff", "stat_multiply", "stat_fixed", "in_hand_buff",
         "temporary_buff", "stat_loss", "debuff"}
CELL = re.compile(r"^(.*\S)\s*\[([a-z_,]+)\]$")


def faction_concepts():
    out = {}
    with open(os.path.join(ROSTER, "work", "kernel_factions.tsv")) as f:
        for r in csv.DictReader(f, delimiter="\t"):
            out[r["letter"]] = set(filter(None, r["kernel"].split(","))) | set(filter(None, r["added"].split(",")))
    return out


def all_concepts():
    with open(os.path.join(ROSTER, "work", "concepts.tsv")) as f:
        return {r["concept"] for r in csv.DictReader(f, delimiter="\t")}


def bad_words(text):
    return [w for w in BAD_WORDS if re.search(r"\b" + re.escape(w) + r"\b", text.lower())]


def board():
    """For each row of the board at round end: the best of the two sets, by round (index 1-8; 8 = round 8 and later)."""
    best = {}
    folder = os.path.join(ROSTER, "work", "moments")
    for name in sorted(os.listdir(folder)) if os.path.isdir(folder) else []:
        if not name.endswith(".tsv"):
            continue
        part = False
        for line in open(os.path.join(folder, name)):
            if line.startswith("# the board"):
                part = True
            if not part or line.startswith("#") or line.startswith("state"):
                continue
            c = line.rstrip("\n").split("\t")
            for i, v in enumerate(c[3:], 1):
                if v:
                    b = best.setdefault(c[0], {})
                    b[i] = max(b.get(i, 0), float(v))
    return best


def row(best, start):
    return next((v for k, v in best.items() if k.startswith(start)), None)


def check_numbers(L, r, best, fails):
    try:
        strong, kr, kc = int(r.get("strong_from") or ""), int(r.get("key_round") or ""), float(r.get("key_cost") or "")
        need = {c: float(r.get(c) or "") for c in PLAN_NUMBERS}
    except ValueError:
        fails.append(f"{L} plan: strong_from, key_round, key_cost, front, bases and hand must be numbers")
        return
    if not best:
        fails.append("work/moments/: no counts of real games (node factions/roster/work/moment_counts.js)")
        return
    rs, rk = min(max(strong, 1), 8), min(max(kr, 1), 8)
    for c, start in PLAN_NUMBERS.items():
        b = row(best, start)
        if b and need[c] > round(b.get(rs, 0), 1):                 # real games are compared as printed, to one decimal
            fails.append(f"{L} plan {c}: needs {need[c]:g} in round {strong}; real games reach {b.get(rs, 0):g} at most")
    gave, lanes = row(best, "supply a lane gave"), row(best, "lanes with a unit")
    if gave and lanes:
        lane = gave.get(rk, 0) * 3 / max(lanes.get(rk, 1), 1)
        if kc > round(lane, 1):
            fails.append(f"{L} plan key_cost: {kc:g} in round {kr}; a lane with units gives about {lane:.1f} then")


# Kaptain's cases: plans that promise more than real games hold; each must fail
CASES = [
    ("A", {"strong_from": "3", "front": "9", "bases": "1", "hand": "3", "key_round": "2", "key_cost": "1"}, "front"),
    ("D", {"strong_from": "2", "front": "2", "bases": "2", "hand": "3", "key_round": "2", "key_cost": "1"}, "bases"),
    ("C", {"strong_from": "6", "front": "3", "bases": "1", "hand": "10", "key_round": "3", "key_cost": "1"}, "hand"),
    ("E", {"strong_from": "3", "front": "3", "bases": "1", "hand": "3", "key_round": "2", "key_cost": "4"}, "key_cost"),
]


def self_test(best):
    for L, r, what in CASES:
        f = []
        check_numbers(L, r, best, f)
        assert any(f" {what}:" in x for x in f), f"plan check misses: {L} {what} {r}"


def check_plans(have, fails):
    syn = {}
    with open(os.path.join(ROSTER, "work", "synergies.tsv")) as f:
        for r in csv.DictReader(f, delimiter="\t"):
            syn.setdefault(r["letter"], set()).add(frozenset((r["a"], r["b"])))
    path = os.path.join(ROSTER, "plans.tsv")
    if not os.path.exists(path):
        fails.append("plans.tsv: missing")
        return
    with open(path) as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    for L in sorted(set(have) - {r["letter"] for r in rows}):
        fails.append(f"{L}: no plan")
    seen = {c: {} for c in PLAN_TEXT}
    best = board()
    if best:
        self_test(best)
    for r in rows:
        L = r["letter"]
        if L not in have:
            fails.append(f"{L}: plan of no faction of step 6")
            continue
        for c in PLAN_TEXT:
            text = (r.get(c) or "").strip().lower()
            if not text:
                fails.append(f"{L} plan {c}: empty")
                continue
            for w in bad_words(text):
                fails.append(f"{L} plan {c}: '{w}' breaks the game's rules")
            for other, otext in seen[c].items():
                if otext == text:
                    fails.append(f"{L} plan {c}: same words as {other}")
            seen[c][L] = text
        jobs = []
        for c in JOBS:
            pair = frozenset((r.get(c) or "").strip().split("+"))
            jobs.append(pair)
            if len(pair) != 2 or pair not in syn.get(L, set()):
                fails.append(f"{L} plan {c}: '{r.get(c)}' is not a synergy of the faction")
            elif pair <= STATS:
                fails.append(f"{L} plan {c}: '{r.get(c)}' is two stats only")
        check_numbers(L, r, best, fails)
        if len(set(jobs)) < 3:
            fails.append(f"{L} plan: take, hold and remove are not three different synergies")


def main():
    fails = []
    have = faction_concepts()
    known = all_concepts()
    with open(os.path.join(ROSTER, "answers.tsv")) as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    letters = [r["letter"] for r in rows]
    for L in sorted(set(have) - set(letters)):
        fails.append(f"{L}: no answers")
    for L in sorted(set(letters) - set(have)):
        fails.append(f"{L}: not a faction of step 6")
    seen = {a: {} for a in ANSWERS}
    for r in rows:
        L = r["letter"]
        if L not in have:
            continue
        for a in ANSWERS:
            cell = (r.get(a) or "").strip()
            m = CELL.match(cell)
            if not m:
                fails.append(f"{L} {a}: missing, or no concepts in brackets at the end")
                continue
            text, cs = m.group(1).lower(), set(m.group(2).split(","))
            for c in sorted(cs - known):
                fails.append(f"{L} {a}: '{c}' is no concept of the library")
            if a == "blind":
                for c in sorted(cs & have[L]):
                    fails.append(f"{L} blind: the faction has '{c}'")
            else:
                for c in sorted(cs & known - have[L]):
                    fails.append(f"{L} {a}: '{c}' is not one of its concepts")
            for w in bad_words(text):
                fails.append(f"{L} {a}: '{w}' breaks the game's rules")
            for other, (otext, ocs) in seen[a].items():
                if otext == text:
                    fails.append(f"{L} {a}: same words as {other}")
                if ocs == cs:
                    fails.append(f"{L} {a}: same concepts as {other} ({','.join(sorted(cs))})")
            seen[a][L] = (text, cs)
        cares = (r.get("cares") or "").strip().lower()
        if cares not in GAME_THINGS:
            fails.append(f"{L} cares: '{cares}' is not one of the game's own things")
    check_plans(have, fails)
    for x in fails:
        print(x)
    print("FAIL" if fails else "PASS")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
