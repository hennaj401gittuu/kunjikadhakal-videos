"""Hard Malayalam Riddles #4: checks that every riddle has exactly one answer."""
import itertools
from fractions import Fraction as F
# R1 bell: 6 strikes span 5 s -> gap = 5/(6-1); 12 strikes span 11 gaps
gap = F(5, 6 - 1); r1 = gap*(12 - 1); assert r1 == 11; print('R1 seconds', r1)
# R2 slow watch: watch advances 50 min per real 60 min; set right at 6:00 AM (360 min); watch shows 4 PM (960 min)
watch_elapsed = 960 - 360
real_elapsed = F(watch_elapsed)*F(60, 50); real = 360 + real_elapsed
assert real == 18*60; print('R2 real time', real/60, 'h = 6 PM')
sols = [m for m in range(360, 24*60) if F(m - 360)*F(50, 60) == watch_elapsed]; assert sols == [1080]
# R3 bridge: 72 km/h = 20 m/s; distance = 400 + 200
v = F(72*1000, 3600); assert v == 20; r3 = F(400 + 200)/v; assert r3 == 30; print('R3 seconds', r3)
# R4 tins: labels B, J, M all wrong; contents a permutation (derangement). Picking from one tin reveals ONE chip:
# from a single-type tin: its type; from the mixed tin: banana or jackfruit (either).  Which tin always identifies everything?
labels = ['B', 'J', 'M']
arr = [p for p in itertools.permutations(labels) if all(p[i] != labels[i] for i in range(3))]
assert len(arr) == 2
good = []
for i, lab in enumerate(labels):
    ok = True
    for chip in ('B', 'J'):
        consistent = [p for p in arr if (p[i] == chip or p[i] == 'M')]
        # contents compatible with seeing that chip; if only one arrangement fits, solved
        if len(consistent) > 1: ok = False
    if ok: good.append(lab)
assert good == ['M'], good; print('R4 pick from the tin labelled', good[0])
# R5 hill: 6 km up at 2, 6 km down at 6
avg = F(12)/(F(6, 2) + F(6, 6)); assert avg == 3; print('R5 avg km/h', avg)
# R6 Monty Hall: player picks 1; host knows, always opens an empty unpicked box (random if two)
win_stay = win_switch = F(0)
for gold in (1, 2, 3):
    opts = [b for b in (2, 3) if b != gold]
    for o in opts:
        pr = F(1, 3)*F(1, len(opts))
        sw = [b for b in (1, 2, 3) if b not in (1, o)][0]
        win_stay += pr*(gold == 1); win_switch += pr*(gold == sw)
assert win_switch == F(2, 3) and win_stay == F(1, 3); print('R6 switch wins', win_switch)
# conditional on host opening box 3
p3 = {g: F(1, 3)*(F(1, 2) if g == 1 else (1 if g == 2 else 0)) for g in (1, 2, 3)}
tot = sum(p3.values()); assert p3[2]/tot == F(2, 3); print('R6 given box 3 opened: switch to 2 wins', p3[2]/tot)
print('ALL OK')
