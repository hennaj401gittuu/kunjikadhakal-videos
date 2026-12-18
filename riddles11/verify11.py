"""Checks every answer of Hard Malayalam Riddles #11."""
from fractions import Fraction as F
import itertools
# R1 grandma years = Anu months, sum 78 (integer years)
sol = [(g, a) for g in range(1, 120) for a in range(0, 20) if g == 12*a and g + a == 78]
assert sol == [(72, 6)], sol; print('R1', sol)
# R2
assert sum(range(1, 101)) == 5050 == 50*101; print('R2 5050')
# R3 average speed
t = F(60, 30) + F(60, 60); assert F(120)/t == 40; print('R3 40 km/h')
# R4 digits 1..300
assert sum(len(str(p)) for p in range(1, 301)) == 792 == 9 + 180 + 603; print('R4 792')
# R5 8 chapatis, 3 people equal: given to Jose
each = F(8, 3); r, k = 5 - each, 3 - each
assert (r*3, k*3) == (7, 1) and (80*r/(r + k), 80*k/(r + k)) == (70, 10); print('R5 70/10')
# R6 product 36, sum ambiguous, unique eldest
tr = [c for c in itertools.combinations_with_replacement(range(1, 37), 3) if c[0]*c[1]*c[2] == 36]
sums = {}
for c in tr: sums.setdefault(sum(c), []).append(c)
amb = [v for v in sums.values() if len(v) > 1]
assert amb == [[(1, 6, 6), (2, 2, 9)]], amb
ans = [c for c in amb[0] if c[2] > c[1]]
assert ans == [(2, 2, 9)]; print('R6', ans, sorted(tr))
