"""Step 8.2: each faction's synergies that real cards really link, in 2+ games. A link made only by a tribe tag, a
hit on the enemy player or hero, or a life total is dropped (none exist in Three Bases). Prints, per synergy, the games
and one real card pair per game with the reason it links (the reason gives the keyword's moment: a death, an attack...).
Run: python3 real_links.py <letter> [letter ...]"""
import csv,collections,re,sys
import os
W=os.path.dirname(os.path.abspath(__file__))
FAKE=re.compile(r"player|hero|leader|\bHP\b|nexus|is an? (?!Spell|spell|unit)[A-Z][\w' -]* it (asks|counts)|type: has |it names|enemy player")
def main():
    syn=collections.defaultdict(set)
    for r in csv.DictReader(open(f'{W}/synergies.tsv'),delimiter='\t'): syn[r['letter']].add(tuple(sorted((r['a'],r['b']))))
    ok=collections.defaultdict(lambda: collections.defaultdict(list)); bad=collections.Counter()
    for r in csv.DictReader(open(f'{W}/synergy_cards.tsv'),delimiter='\t'):
        k=(r['a'],r['b'])
        if r['card_1_gives']!=r['a']: continue
        if FAKE.search(r['link']): bad[k]+=1; continue
        ok[k][r['game']].append(f"{r['card_1']} -> {r['card_2']} [{r['link'].split('(')[0].strip()[:55]}]")
    for L in sys.argv[1:]:
        rows=[(k,ok[k]) for k in syn[L] if len(ok[k])>=2]
        rows.sort(key=lambda x:-len(x[1]))
        print(f'== {L}: {len(rows)} pairs with real links in 2+ games (of {len(syn[L])})')
        for k,g in rows:
            print(' ',k[0],'+',k[1],len(g),'games |',' || '.join(f'{gm}: {v[0]}' for gm,v in list(g.items())[:3]))
if __name__ == '__main__': main()
