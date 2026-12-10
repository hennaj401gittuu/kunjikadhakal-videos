"""The Pawn Receipt: Vinu's gold chain is worth 60000. He pawns it at Suma Finance for 40000 (pawn receipt),
next day sells the receipt to Ashraf for 10000, Ashraf pays Suma 40000 (no interest) and takes the chain.
Did Vinu gain or lose, and how much? Track every rupee, the chain and the receipt for every person."""
VAL = 60000
cash = {'Vinu': 0, 'Ashraf': 0, 'Suma': 0}
has = {'chain': 'Vinu', 'receipt': None}
def give(a, b, amt): cash[a] -= amt; cash[b] += amt
# pawn
assert has['chain'] == 'Vinu'; has['chain'] = 'Suma'; give('Suma', 'Vinu', 40000); has['receipt'] = 'Vinu'
# receipt sold
assert has['receipt'] == 'Vinu'; has['receipt'] = 'Ashraf'; give('Ashraf', 'Vinu', 10000)
# redeemed
assert has['receipt'] == 'Ashraf' and has['chain'] == 'Suma'; give('Ashraf', 'Suma', 40000); has['chain'] = 'Ashraf'; has['receipt'] = None
assert sum(cash.values()) == 0
worth = {p: cash[p] + (VAL if has['chain'] == p else 0) for p in cash}
start = {'Vinu': VAL, 'Ashraf': 0, 'Suma': 0}
net = {p: worth[p] - start[p] for p in cash}
print(cash, has, net)
assert net == {'Vinu': -10000, 'Ashraf': 10000, 'Suma': 0}
print('ANSWER: Vinu LOST ₹10000 (got 40000 + 10000 = 50000 for a 60000 chain); Ashraf +10000, Suma 0')
