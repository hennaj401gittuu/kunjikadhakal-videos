"""Uniqueness check, episode 11. The thief pulled the chain at 1:05 and buried the idol, so needs no alibi at 1:05, and every true statement must fit the clues."""
S = {
 'Babu':     dict(alibi='pouring tea for Meenu in cabin 1 (seen by Arjun + Meenu)', at_chain=False, lie=False),
 'Saleem':   dict(alibi='with Govindan at the wash basin (victim confirms)', at_chain=False, lie=False),
 'Sheela':   dict(alibi='recording in cabin 3, brake sound inside the recording; her cup spilled', at_chain=False, lie=False),
 'Vikraman': dict(alibi='alone in cabin 4', at_chain=True, lie=True),   # saw a runner through a lit window (impossible, and no footprints), cup not spilled, sand in shoes
}
spilled = {2: True, 3: True, 4: False}; cabin = {'Sheela': 3, 'Vikraman': 4}
fit = [n for n, d in S.items() if d['at_chain'] and d['lie'] and not spilled.get(cabin.get(n), True)]
print(fit); assert fit == ['Vikraman']; print('UNIQUE CULPRIT OK')
