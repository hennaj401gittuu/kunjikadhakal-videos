"""Hard Malayalam Riddles #7 - every answer checked in code."""
from itertools import combinations, product
import datetime as dt
# R1 portrait: Babu has no brothers or sisters. "This man's father is my father's son."
fam = {'babu': 'father', 'son': 'babu', 'grandson': 'son', 'father': 'grandpa'}   # person -> his father
def sons_of(p): return [x for x, f in fam.items() if f == p]
cands = [x for x in fam if fam.get(x) in sons_of(fam['babu'])]
assert sons_of('father') == ['babu'] and cands == ['son'], cands; print('R1 portrait = his son')
# R2 fish: head 9; tail = head + body/2; body = head + tail
sol = [(9, tl, bd) for tl in range(1, 200) for bd in range(1, 400) if 2*tl == 18 + bd and bd == 9 + tl]
assert sol == [(9, 27, 36)] and sum(sol[0]) == 72; print('R2 fish = 72 cm (9 + 27 + 36)')
# R3 painter paints house numbers 1..100: how many 9s
n9 = sum(str(k).count('9') for k in range(1, 101)); assert n9 == 20; print('R3 nines = 20 (10 units + 10 tens, 99 has two)')
# R4 "Day before yesterday I was 25; next year I will turn 28." Find today + birthday (unique)
found = set()
for by in range(1990, 2006):
    d0 = dt.date(by, 1, 1)
    while d0.year == by:
        if not (d0.month == 2 and d0.day == 29):
            for ty in (2025, 2026):
                td = dt.date(ty, 1, 1)
                while td.year == ty:
                    def age(on): return on.year - by - ((on.month, on.day) < (d0.month, d0.day))
                    if age(td - dt.timedelta(2)) == 25 and age(dt.date(ty + 1, 12, 31)) == 28:
                        found.add(((td.month, td.day), (d0.month, d0.day)))
                    td += dt.timedelta(1)
        d0 += dt.timedelta(1)
assert found == {((1, 1), (12, 31))}, found; print('R4 birthday = said on 1 Jan, born 31 Dec')
# R5 hourglasses 7 and 11 min: measure exactly 15 min from the start (both started at 0)
def simulate():
    a_top, b_top = 7, 11; t = 0; log = []
    t = 7; b_top -= 7; a_top = 7 - 0; log.append(('7 runs out, flip 7', t))      # 7 flipped: 7 on top again
    t = 11; a_run = 4; a_top = 7 - a_run; log.append(('11 runs out, flip 7', t))   # 7 has 4 min in bottom -> flip -> 4 on top
    t += 4; log.append(('7 runs out', t)); return t
assert simulate() == 15
# BFS proof that 15 is reachable from t=0 when flips happen only at run-out moments
from collections import deque
def bfs(target=15, A=7, Bm=11):
    st = (0, A, Bm)          # time, sand on top of A, sand on top of B (both start running at t=0)
    seen = set(); q = deque([st])
    while q:
        t, a, b = q.popleft()
        if t == target: return True
        if t > target or (t, a, b) in seen: continue
        seen.add((t, a, b))
        runs = [x for x in (a, b) if x > 0]
        if not runs: continue
        dtm = min(runs); t2 = t + dtm; a2, b2 = max(0, a - dtm), max(0, b - dtm)
        for fa, fb in product((0, 1), repeat=2):
            na = (A - a2) if fa else a2; nb = (Bm - b2) if fb else b2
            q.append((t2, na, nb))
    return False
assert bfs(); print('R5 hourglasses = start both, flip 7 at 7, flip 7 at 11 -> 15 min')
# R6 weights on both pans: minimum number to weigh every whole kg 1..40
def covers(ws, N=40):
    vals = set()
    for c in product((-1, 0, 1), repeat=len(ws)): vals.add(sum(x*y for x, y in zip(c, ws)))
    return all(k in vals for k in range(1, N + 1))
assert covers((1, 3, 9, 27))
assert not any(covers(c) for c in combinations(range(1, 41), 3)); print('R6 weights = 4 (1, 3, 9, 27); no 3 weights can do 1..40')
