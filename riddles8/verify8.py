"""Checks every answer of Hard Malayalam Riddles #8."""
from fractions import Fraction as F
import itertools
# R1: 10 friends; each counter counts everyone except himself -> 9 every time, nobody missing
friends = list(range(10))
counts = [len([f for f in friends if f != c]) for c in friends]
assert set(counts) == {9} and len(friends) == 10; print('R1 nobody missing (each counted 9 = forgot himself)')
# R2: umbrella + cover = 110, umbrella - cover = 100 (paise brute force)
sols = [(u, c) for c in range(0, 11001) for u in [11000 - c] if u - c == 10000]
assert sols == [(10500, 500)]; print('R2 cover = ₹5')
# R3: at 6 sister = 3; now 70 -> 67 (difference constant)
assert 70 - (6 - 6//2) == 67; print('R3 Leela = 67')
# R4: 3 plane cuts of a cylinder: max pieces with 3 planes = 8 (cake numbers 1,2,4,8); our cuts: 2 vertical perpendicular diameters + 1 horizontal mid-plane
import random
def piece(x, y, z): return (x > 0, y > 0, z > 0.5)
pts = set()
random.seed(1)
vol = {}
for _ in range(200000):
    r, a, z = random.random()**0.5, random.random()*6.283185, random.random()
    import math; p = piece(r*math.cos(a), r*math.sin(a), z); vol[p] = vol.get(p, 0) + 1
assert len(vol) == 8 and max(vol.values())/min(vol.values()) < 1.03; print('R4 8 equal pieces with 3 cuts')
# R5: overlaps after 12:00 noon up to and including 12:00 midnight: minute hand 6 deg/min, hour 0.5 deg/min
ov = [m for m in [F(720*k, 11) for k in range(1, 12)] if 0 < m <= 720]
assert len(ov) == 11 and ov[-1] == 720
print('R5 11 times:', [f'{int(m//60)}:{int(m%60):02d}' for m in ov])
assert not any(660 < m < 720 for m in ov)
# R6: cap falls at bridge; rower speed v (rel. water) upstream for 10 min, turns, meets cap 1 km downstream. current c.
for v in (4, 6, 9, 12, 20):
    c = 3.0   # candidate; verify by solving meeting time
    # positions (km, downstream +): boat after 10 min upstream: (c - v)*(1/6); then moves (c + v); cap at c*t
    t_meet = ((v - c)/6 + 0)/( (c + v) - c ) + 1/6     # time from cap drop
    # boat pos at 1/6: -(v-c)/6 ; then boat pos = -(v-c)/6 + (c+v)(t-1/6) ; cap = c t -> solve
    tm = 1/6 + ((v - c)/6 + c/6)/v
    assert abs(tm - 1/3) < 1e-12 and abs(c*tm - 1.0) < 1e-12
# uniqueness: c*t_meet = 1 with t_meet = 1/3 h for any v -> c = 3
print('R6 current = 3 km/h (meeting always 20 min after drop, any rowing speed)')
print('ALL OK')
