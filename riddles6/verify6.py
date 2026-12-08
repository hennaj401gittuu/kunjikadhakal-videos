"""Hard Malayalam Riddles #6 - every answer checked in code."""
from fractions import Fraction as F
from itertools import combinations
# R1 houseboat ladder: 10 rungs above water, 30 cm apart, water rises 20 cm/h for 4 h; the boat floats.
def rungs_above(hours, boat_floats=True):
    rise = 20*hours; boat_rise = rise if boat_floats else 0
    return sum(1 for k in range(10) if 30*k + boat_rise - rise >= 0)   # rung k at 30k cm above the start waterline
assert rungs_above(4) == 10; print('R1 ladder = still 10 rungs (wrong if boat fixed:', rungs_above(4, False), ')')
# R2 boat painting: Kuttan 6 days, Appu 3 days, together
together = 1/(F(1, 6) + F(1, 3)); assert together == 2; print('R2 painting = 2 days')
# R3 triangles: apex A, base points on y=0 at x=0,1,2,3,4 (5 lines from apex), plus one horizontal line half way
A = (F(2), F(2)); base = [(F(x), F(0)) for x in range(5)]
mid = [((A[0] + b[0])/2, F(1)) for b in base]
segs = [[A, base[k], mid[k]] for k in range(5)] + [base, mid]          # each drawn line = set of points on it
pts = set(p for s in segs for p in s)
def online(p, q): return any(p in s and q in s for s in segs)
def col(p, q, r): return (q[0]-p[0])*(r[1]-p[1]) - (q[1]-p[1])*(r[0]-p[0]) == 0
tri = [c for c in combinations(pts, 3) if not col(*c) and online(c[0], c[1]) and online(c[1], c[2]) and online(c[0], c[2])]
assert len(tri) == 20, len(tri); print('R3 triangles = 20')
# R4 17 elephants: 1/2, 1/3, 1/9, no cutting; borrow one
n = 17 + 1; parts = (n//2, n//3, n//9)
assert n % 2 == n % 3 == n % 9 == 0 and sum(parts) == 17 and parts == (9, 6, 2); print('R4 elephants = 9, 6, 2 (borrowed one returned)')
# R5 3x3x3 iced cake (all 6 faces iced): pieces with exactly 2 iced faces
cnt = {}
for x in range(3):
    for y in range(3):
        for z in range(3):
            f = sum(v in (0, 2) for v in (x, y, z)); cnt[f] = cnt.get(f, 0) + 1
assert cnt == {3: 8, 2: 12, 1: 6, 0: 1}, cnt; print('R5 cake: exactly 2 iced faces = 12 (3:8, 1:6, 0:1)')
# R6 milk & water: 100 ml each, spoon s ml milk -> water, stir, spoon s ml mixture back
for s in (5, 10, 20, 37):
    milkG = {'m': F(100) - s, 'w': F(0)}; watG = {'m': F(s), 'w': F(100)}
    tot = watG['m'] + watG['w']; bm, bw = F(s)*watG['m']/tot, F(s)*watG['w']/tot
    watG['m'] -= bm; watG['w'] -= bw; milkG['m'] += bm; milkG['w'] += bw
    assert milkG['w'] == watG['m']
print('R6 milk/water = exactly equal (e.g. spoon 10 ml: 100/11 ml each)')
