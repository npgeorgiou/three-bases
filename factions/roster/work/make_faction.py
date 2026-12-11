"""One faction from the concepts Kaptain gives, made the way step 6 makes the roster's factions (kernel_factions.py).
python3 factions/roster/work/make_faction.py "armour" "heal" ["<concept>" ...] [--name "Can't be broken"] [--alone]
  (from the repo, about half a minute) -> factions/roster/work/made/<name>.md, one faction sheet like kernel_factions.md.
A concept is named by its key or by words of its plain name.
1. Its kernel: the concepts given.
2. What it is about: the kernel and the concepts placed in it; its decks, deck style
   and what of it acts on enemy units come from these.
   Its other concepts are placed the way step 6 places them; with the roster, the roster's factions keep their concepts
   and the new faction shares at most 3 tenths of the smaller faction's concepts with each of them.
3. With the roster (the default): the page shows the factions it shares most concepts with. With --alone, the roster is
   not looked at. Its partners come from step 7 (combo_rate.py) once it is in the roster."""
import collections, csv, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
args = sys.argv[1:]
ALONE = '--alone' in args
NAME = args[args.index('--name') + 1] if '--name' in args else None
words = [a for i, a in enumerate(args) if not a.startswith('--') and (i == 0 or args[i - 1] != '--name')]
if not words: sys.exit(__doc__)
import kernel_factions as K  # its data and the step 6 functions (the roster itself is not run)


def find(word):
    """a concept key from its key or words of its plain name"""
    if word in K.usable: return word
    hits = [c for c in K.usable if all(w in K.plain.get(c, c).lower() for w in re.findall(r'\w+', word.lower()))]
    if not hits: sys.exit(f'No usable concept for "{word}".')
    paren = lambda c: re.findall(r'\((.*)\)', K.plain.get(c, c))
    return min(hits, key=lambda c: (word.lower() not in c, not any(word.lower() in p.lower() for p in paren(c)), len(K.plain.get(c, c)), c))


kernel = list(dict.fromkeys(find(w) for w in words))
name = NAME or ' + '.join(K.name(c) for c in kernel)
roster = [] if ALONE else list(csv.DictReader(open(os.path.join(HERE, 'kernel_factions.tsv'), encoding='utf-8'), delimiter='\t'))
others = [{'kernel': f['kernel'].split(','), 'frozen': [c for c in f['added'].split(',') if c]} for f in roster]
bycards, bydecks, fits = K.place(others + [{'kernel': kernel}])[-1]
mine = kernel + bycards + bydecks
shares = []
if roster:
    rows = [(len(set(mine) & set(f['kernel'].split(',') + [c for c in f['added'].split(',') if c])), f['name']) for f in roster]
    shares = [n for s, n in sorted(rows, key=lambda t: (-t[0], t[1])) if s][:3]
page = K.sheet(name, '', '', [('Kernel', [K.name(c) for c in kernel]), ('Placed, linked mostly by real cards', [K.name(c) for c in bycards]), ('Placed, linked mostly by real decks', [K.name(c) for c in bydecks])],
               [c for c in mine if c in K.hurts], K.markers_of(K.kernel_decks(mine)))
page += (['### Shares most concepts with', ''] + [f'- {n}' for n in shares] + ['']) if roster else ['Made alone: the roster was not looked at.', '']
os.makedirs(os.path.join(HERE, 'made'), exist_ok=True)
out = os.path.join(HERE, 'made', re.sub(r'[^\w]+', '_', name.lower()).strip('_') + '.md')
open(out, 'w', encoding='utf-8').write('\n'.join(page) + '\n')
print('\n'.join(page)); print('->', out)
