"""Hard Malayalam Riddles #3: brute-force/ledger checks that every riddle has exactly one answer."""
import itertools
from fractions import Fraction as F
# R1 doubling: covered fraction day d = 2**(d-30); half covered day
half = [d for d in range(1, 31) if F(2)**(d-30) == F(1, 2)]; assert half == [29]; print('R1 day', half[0])
# R2 tablets at 0, 30, 60 minutes
times = [k*30 for k in range(3)]; assert times[-1] == 60; print('R2 minutes', times[-1])
# R3 socks: smallest k so EVERY colour sequence of k socks (10 B, 10 W) has a pair
def sure_pair(k):
    for seq in itertools.product('BW', repeat=k):
        if seq.count('B') > 10 or seq.count('W') > 10: continue
        if max(seq.count('B'), seq.count('W')) < 2: return False
    return True
k = next(k for k in range(1, 21) if sure_pair(k)); assert k == 3; print('R3 socks', k)
# black pair guarantee (bonus line): worst case all 10 white first
kb = next(k for k in range(1, 21) if all(min(k - w, 10) >= 2 for w in range(0, min(k, 10) + 1) if k - w <= 10)); assert kb == 12; print('R3 black pair', kb)
# R4 siblings: girl sees g-1 sisters and b brothers (equal); boy sees b-1 brothers and g sisters (g = 2(b-1))
sol = [(g, b) for g in range(1, 50) for b in range(1, 50) if g - 1 == b and g == 2*(b - 1)]; assert sol == [(4, 3)]; print('R4 girls,boys', sol[0])
# R5 hens: rate per hen-day
r = F(3, 2)/(F(3, 2)*F(3, 2)); eggs = 6*6*r; assert eggs == 24; print('R5 eggs', eggs)
# R6 8 pots, one test round: n tasters give 2**n outcomes; need >= 8 and an explicit assignment
assert 2**2 < 8 <= 2**3
taste = {'ARJUN': [2, 4, 6, 8], 'MEENU': [3, 4, 7, 8], 'RAJU': [5, 6, 7, 8]}
pattern = {p: tuple(p in v for v in taste.values()) for p in range(1, 9)}
assert len(set(pattern.values())) == 8   # every pot gives a different pain pattern
assert pattern[7] == (False, True, True) and pattern[1] == (False, False, False)
print('R6 tasters 3; Meenu+Raju sick -> pot', [p for p, v in pattern.items() if v == (False, True, True)][0])
print('ALL OK')
