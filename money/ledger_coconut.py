"""Ledger for 'The Missing ₹10' (coconut market). Tracks every coconut and rupee.
Ammini: 30 coconuts at 2 for ₹10. Kuttan: 30 coconuts at 3 for ₹10. Expected 150+100=250.
Kuttan leaves; Ammini sells all 60 at 5 for ₹20 (12 sales). Customers pay exactly; nobody steals."""
from fractions import Fraction as F
stock = {'Ammini': 30, 'Kuttan': 30}
expected = {'Ammini': F(10, 2)*30, 'Kuttan': F(10, 3)*30}
assert expected == {'Ammini': 150, 'Kuttan': 100}
pile = stock['Ammini'] + stock['Kuttan']; cash = 0; sales = 0
while pile >= 5: pile -= 5; cash += 20; sales += 1
assert pile == 0 and sales == 12 and cash == 240
missing = sum(expected.values()) - cash
assert missing == 10
# where it goes: each coconut now fetches ₹4
a_loss = expected['Ammini'] - 30*F(4); k_gain = 30*F(4) - expected['Kuttan']
assert (a_loss, k_gain) == (30, 20) and a_loss - k_gain == missing
# the 'combined' price is really 5 for (10*30/... ) -> fair blended price for 60 = 250/60 = ₹4.17 each
print('cash', cash, 'missing', missing, 'Ammini-side', -a_loss, 'Kuttan-side', +k_gain)
# Also: the correct way: 2-for-10 runs out? Ammini's 30 need 15 pairs, Kuttan's 30 need 10 triples; a 5-pack = 2+3 works only 10 times (uses 20+30), leaving 10 of Ammini's dear coconuts sold at 5 for 20 (should be ₹50, got ₹40) -> ₹10.
packs = min(30//2, 30//3); left_A = 30 - packs*2; left_K = 30 - packs*3
assert (packs, left_A, left_K) == (10, 10, 0)
assert packs*20 + (left_A//5)*20 == 240 and packs*20 + left_A*5 == 250
print('OK unique answer: ₹10 never stolen; last 10 of Ammini\'s ₹5 coconuts sold at ₹4 each')
