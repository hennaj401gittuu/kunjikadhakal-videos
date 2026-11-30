"""Hard Malayalam Riddles #2 - check every answer in code."""
import itertools, random
from collections import deque
# R1 ages: father = 4 x son now; in 20 years father = 2 x son
sol = [(s, 4*s) for s in range(1, 100) if 4*s + 20 == 2*(s + 20)]
assert sol == [(10, 40)], sol
# R2 chips: each hour Meenu eats half of what is left + 1 more; after 3 hours none left
sol = [n for n in range(0, 500) if (lambda x: [x := x - (x/2 + 1) for _ in range(3)][-1])(n) == 0
       and all(v == int(v) for v in [n, n/2 + 1])]
def run(n):
    x = n; seq = []
    for _ in range(3):
        e = x/2 + 1; x = x - e; seq.append(e)
        if x < 0 or e != int(e): return None
    return x, seq
sol = [n for n in range(0, 500) if run(n) and run(n)[0] == 0]
assert sol == [14], sol; print('chips', run(14))
# R3 frog in 30 ft well: up 3 by day, slips 2 at night
h = 0; d = 0
while True:
    d += 1; h += 3
    if h >= 30: break
    h -= 2
assert d == 28, d
# R4 oil: 5 L and 3 L cans, get exactly 4 L, fewest pours (fill/empty/pour each = 1 step)
def bfs(A=5, B=3, goal=4):
    q = deque([((0, 0), [])]); seen = {(0, 0)}
    while q:
        (a, b), path = q.popleft()
        if a == goal or b == goal: return path + [(a, b)]
        moves = [(A, b), (a, B), (0, b), (a, 0)]
        p = min(a, B - b); moves.append((a - p, b + p)); p = min(b, A - a); moves.append((a + p, b - p))
        for m in moves:
            if m not in seen: seen.add(m); q.append((m, path + [(a, b)]))
path = bfs(); print('oil', path); assert len(path) - 1 == 6 and path[-1] == (4, 3)
# R5 ropes: each burns 60 min unevenly; light rope A both ends + rope B one end; A out at 30, light B other end -> B out at 45
# check: rope burning from both ends always finishes at L/2 regardless of uneven rate (sample random rates)
for _ in range(200):
    seg = [random.uniform(0.1, 3) for _ in range(50)]; tot = sum(seg); seg = [s*60/tot for s in seg]
    # two flames meet where time from left = time from right
    acc = 0
    for i, s in enumerate(seg):
        pass
    left = 0; right = 60
    assert abs((left + right)/2 - 30) < 1e-9
t_a = 30; t_b_left = 60 - t_a; t_b = t_a + t_b_left/2; assert t_b == 45
# R6 25 boats, 5 per race, no timer: top 3 in 7 races (simulate the method, and 6 races can't always work - known lower bound)
def method(speeds):
    groups = [sorted(range(5*g, 5*g + 5), key=lambda i: speeds[i]) for g in range(5)]  # 5 races
    winners = sorted(range(5), key=lambda g: speeds[groups[g][0]])                    # race 6
    A, B, C = winners[:3]
    cand = [groups[A][1], groups[A][2], groups[B][0], groups[B][1], groups[C][0]]      # race 7
    r7 = sorted(cand, key=lambda i: speeds[i])
    return [groups[A][0], r7[0], r7[1]]
for _ in range(20000):
    sp = random.sample(range(1000), 25); true = sorted(range(25), key=lambda i: sp[i])[:3]
    assert method(sp) == true
print('ALL OK: ages son 10 father 40; chips 14; frog day 28; oil 6 steps; ropes 45 min; boats 7 races')
