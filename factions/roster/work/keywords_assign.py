"""Step 8.4: which factions carry each keyword, beyond the factions whose synergy it is (keywords_make.py works those
out), and for a keyword that gives "+1 stat", strength or defence for each faction that carries it. Fill these, run
keywords_make.py, then keyword_check.py (all checks)."""
# a faction a keyword is not for: it neither has it as signature nor carries it, because it already has a keyword with
# nearly the same result; one line each, with the keyword it already has
NOT = {
}
# "+1 stat": strength or defence for each faction that carries it, by its plan (plans.tsv): defence where it holds,
# strength where it removes; e.g. 'Rooted': 'A defence, D defence'
STAT = {
}
