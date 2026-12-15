"""Suku's fake weight: buys 8 kg sardines at 200/kg, sells 'at cost' (200 per '1 kg') with a weight that is really 800 g."""
G = 8000; cash = -200*8; fish = G; real = 800; got = {}
k = 0
while fish >= real:
    fish -= real; cash += 200; k += 1; got[k] = real
assert fish == 0 and sum(got.values()) == G
# any split of sales gives the same total: price per real gram is constant
from fractions import Fraction as F
assert F(200, real)*G - 1600 == cash
print('sales', k, 'income', 200*k, 'PROFIT', cash)
assert cash == 400
