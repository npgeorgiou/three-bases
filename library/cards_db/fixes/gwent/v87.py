"""Gwent records (v87); safe to run twice.
- Master of Puppets moves itself to the opposite row: it goes to the enemy side, so it gains Spying (as Count Caldwell)."""
import glob, json, os
HERE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
n = 0
for P in glob.glob(os.path.join(HERE, "read", "gwent", "batch_*.jsonl")):
    recs = [json.loads(l) for l in open(P) if l.strip()]; ch = False
    for r in recs:
        if r.get("id") != 757268: continue
        do = r["abilities"][0]["do"]
        if any(d.get("keyword") == "Spying" for d in do): continue
        do.append({"act": "give_keyword", "on": {"pick": "self"}, "keyword": "Spying", "lasts": "permanent", "link": "then"}); ch = True; n += 1
    if ch: open(P, "w").write("".join(json.dumps(r, ensure_ascii=False, separators=(",", ":")) + "\n" for r in recs))
print("records changed:", n)
