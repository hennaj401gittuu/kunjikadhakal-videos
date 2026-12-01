"""Brute force: groups of n people with father->son links (each person at most one father in the group, no cycles).
Group must be exactly fathers ∪ sons with |fathers|==2 and |sons|==2 (two fathers and two sons, nobody else).
Each person eats one whole fish, 3 fish, none cut/left/bought  => n must be 3. Check structures."""
import itertools
sols = []
for n in range(1, 6):
    ppl = range(n)
    # father[i] in {None} ∪ others
    for fa in itertools.product([None] + list(ppl), repeat=n):
        if any(fa[i] == i for i in ppl): continue
        ok = True  # no cycles
        for i in ppl:
            seen = set(); j = i
            while j is not None:
                if j in seen: ok = False; break
                seen.add(j); j = fa[j]
            if not ok: break
        if not ok: continue
        sons = {i for i in ppl if fa[i] is not None}
        fathers = {fa[i] for i in ppl if fa[i] is not None}
        if len(sons) == 2 and len(fathers) == 2 and sons | fathers == set(ppl):
            sols.append((n, fa))
ns = sorted({s[0] for s in sols}); print('possible group sizes', ns)
three = [fa for n, fa in sols if n == 3]
print('n=3 structures (labelled):', len(three), three[:6])
# all n=3 structures are a chain grandfather->father->son
for fa in three:
    roots = [i for i in range(3) if fa[i] is None]; assert len(roots) == 1
    mid = [i for i in range(3) if fa[i] == roots[0]]; assert len(mid) == 1
    leaf = [i for i in range(3) if fa[i] == mid[0]]; assert len(leaf) == 1
print('3 fish, 1 whole fish each => exactly 3 people => ONLY answer: grandfather, father, son (chain).')
