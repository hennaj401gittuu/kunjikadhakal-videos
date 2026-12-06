"""Hard Malayalam Riddles #5 - every answer checked in code."""
from fractions import Fraction as F
from itertools import combinations
# R1 jackfruit: weight = 4 kg + half its own weight
sol = [w for w in [F(k, 10) for k in range(1, 400)] if w == 4 + w/2]
assert sol == [8], sol; print('R1 jackfruit = 8 kg')
# R2 log: 10 m log cut into 1 m pieces, 3 min per cut, one cut at a time
cuts = 10 - 1; assert cuts*3 == 27; print('R2 log = 27 min (9 cuts)')
# R3 ducks + goats: 30 heads, 80 legs
s3 = [(d, g) for d in range(31) for g in range(31) if d + g == 30 and 2*d + 4*g == 80]
assert s3 == [(20, 10)], s3; print('R3 = 20 ducks, 10 goats')
# R4 handshakes: 10 friends, every pair shakes once
assert len(list(combinations(range(10), 2))) == 45; print('R4 = 45 handshakes')
# R5 bookworm: 3 volumes left->right on a shelf, spines out. each: cover 0.5 cm, pages 4 cm, cover 0.5 cm.
# a book standing with its spine facing us has its FRONT cover on the RIGHT, so page 1 of vol 1 is at its right side,
# the last page of vol 3 is at its left side.
x = 0.0; book = {}
for v in (1, 2, 3):
    book[v] = dict(left=x, back_cover=(x, x + 0.5), pages=(x + 0.5, x + 4.5), front_cover=(x + 4.5, x + 5.0)); x += 5.0
start = book[1]['pages'][1]        # first page of vol 1 = right edge of its pages
end = book[3]['pages'][0]          # last page of vol 3 = left edge of its pages
assert round(end - start, 3) == 6.0; print('R5 worm =', end - start, 'cm')
# R6 100 doors toggled by students 1..100 (student k toggles every k-th door)
doors = [False]*101
for k in range(1, 101):
    for d in range(k, 101, k): doors[d] = not doors[d]
op = [d for d in range(1, 101) if doors[d]]
assert op == [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]; print('R6 open doors =', len(op), op)
