#!/usr/bin/env python3
"""Checks the seven answers of every faction (factions/roster/answers.tsv, step 8.1).

Each answer cell ends with the faction's concepts it stands on, in brackets: "kills a front unit [destroy,sacrifice]".
"cares" holds one of the game's own things, with no brackets. The checks:
- every faction of work/kernel_factions.tsv has all seven answers, and no other faction is in the table;
- every concept named exists and is one of the faction's concepts (its kernel and the concepts handed to it);
- the blind spot names a concept, and none of the faction's concepts is that concept;
- each answer (all but "cares") differs from every other faction's: other words and another set of concepts;
- "cares" is one of the game's own things;
- no words that break the game's rules (the text outside the brackets).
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
            for w in BAD_WORDS:
                if re.search(r"\b" + re.escape(w) + r"\b", text):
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
    for x in fails:
        print(x)
    print("FAIL" if fails else "PASS")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
