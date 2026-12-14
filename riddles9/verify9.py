"""Checks every answer of Hard Malayalam Riddles #9."""
from fractions import Fraction as F
from collections import deque
# R1 race: Sajeev 100 m while Vinod 90 m. Race 2: Sajeev starts 10 m behind (runs 110 m), Vinod runs 100 m.
vs, vv = F(100), F(90)
ts, tv = F(110)/vs, F(100)/vv
assert ts < tv; margin = 100 - vv*ts
print('R1 Sajeev wins, Vinod at', float(vv*ts), 'm -> margin', float(margin), 'm'); assert margin == 1
# R2 auto: 3 tyres on the road, 4 tyres shared equally, 20000 km
assert 20000*3/4 == 15000; print('R2 each tyre 15000 km')
# R3 boat max 80 kg: Raju 80, Anu 40, Latha 40 -> BFS minimum crossings
W = {'R': 80, 'A': 40, 'L': 40}; ppl = frozenset(W)
def boats(side):
    out = []
    s = sorted(side)
    for i in range(len(s)):
        for j in range(i, len(s)):
            g = frozenset({s[i], s[j]})
            if sum(W[x] for x in g) <= 80: out.append(g)
    return out
start = (ppl, 0); seen = {start: 0}; q = deque([start])
while q:
    left, bs = q.popleft()
    if not left and bs == 1: best = seen[(left, bs)]; break
    side = left if bs == 0 else ppl - left
    for g in boats(side):
        nl = left - g if bs == 0 else left | g
        st = (frozenset(nl), 1 - bs)
        if st not in seen: seen[st] = seen[(left, bs)] + 1; q.append(st)
assert best == 5; print('R3 minimum crossings =', best)
# R4 stone 30 kg, density 2.5 kg/L: in boat displaces 30 L, on the bottom 12 L -> level falls
m, rho = 30, 2.5
assert m/1.0 > m/rho; print('R4 displaced', m, 'L ->', m/rho, 'L: level FALLS')
# R5 10 sacks, coins 10 g, fake sack 9 g; take k coins from sack k, one weighing identifies uniquely
reads = {}
for fake in range(1, 11):
    w = sum(k*(9 if k == fake else 10) for k in range(1, 11)); reads[w] = fake
assert len(reads) == 10 and reads[543] == 7; print('R5 one weighing: 550 - reading = sack; 543 g -> sack 7')
# R6 watermelons 100 kg 99% water -> 98% water
dry = F(100)*F(1, 100); total = dry/F(2, 100)
assert total == 50; print('R6 new weight', total, 'kg')
print('ALL OK')
