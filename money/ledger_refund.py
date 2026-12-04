"""The Umbrella Refund: Sasi sells a ₹300 umbrella to Jomon, who pays ₹500 and gets ₹200 change.
Next day Jomon returns the umbrella and Sasi refunds ₹500 by mistake. Sasi's total loss?"""
led = {'Sasi': {'cash': 0, 'umbrella': 1}, 'Jomon': {'cash': 0, 'umbrella': 0}}
def pay(a, b, amt): led[a]['cash'] -= amt; led[b]['cash'] += amt
def give(a, b): led[a]['umbrella'] -= 1; led[b]['umbrella'] += 1
pay('Jomon', 'Sasi', 500); give('Sasi', 'Jomon')       # buys, pays 500
pay('Sasi', 'Jomon', 200)                               # change 200
give('Jomon', 'Sasi')                                   # returns umbrella
pay('Sasi', 'Jomon', 500)                               # mistaken refund 500
PRICE = 300
val = {p: d['cash'] + d['umbrella']*PRICE for p, d in led.items()}
print(led, val)
assert led['Sasi'] == {'cash': -200, 'umbrella': 1}
assert sum(d['cash'] for d in led.values()) == 0
START = 1*PRICE; assert START - val['Sasi'] == 200 and val['Jomon'] == 200
print('ANSWER: Sasi lost ₹200 (unique: umbrella back, cash -200)')
