"""Stones-in-two-pots logic riddle (Kandupidi 6:30 PM, 18 Dec 2026).
10 white + 10 black stones, 2 clay pots. ALL stones must be used, NO pot empty.
Blindfolded jailer picks a pot at random (1/2 each), then one stone at random from it. White = free.
Brute force over every split: the best split must be unique (up to swapping the two identical pots).
ANSWER (never shown in the Short): 1 white stone alone in one pot, the other 9 white + 10 black in the other
-> 1/2 * 1 + 1/2 * 9/19 = 14/19 ~ 73.7 %."""
from fractions import Fraction as F

NW, NB = 10, 10

def chance(w1, b1):
    w2, b2 = NW - w1, NB - b1
    return F(1, 2) * F(w1, w1 + b1) + F(1, 2) * F(w2, w2 + b2)

def solve():
    res = {}
    for w1 in range(NW + 1):
        for b1 in range(NB + 1):
            if w1 + b1 == 0 or (NW - w1) + (NB - b1) == 0: continue
            res[(w1, b1)] = chance(w1, b1)
    best = max(res.values())
    splits = sorted({tuple(sorted([(w, b), (NW - w, NB - b)])) for (w, b), v in res.items() if v == best})
    return best, splits

if __name__ == '__main__':
    best, splits = solve()
    print('best', best, float(best), 'splits', splits)
    assert len(splits) == 1 and splits[0] == ((1, 0), (9, 10))
    assert chance(5, 5) == F(1, 2)
    print('OK unique')
