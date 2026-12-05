"""The Exact Change Trick: Rafeeq sells a ₹150 torch to Biju, who pays ₹500 and gets ₹350 change.
Biju then says he has exact change, gives ₹150 and asks for his ₹500 back; Rafeeq returns it.
Rafeeq's total loss (cash + torch at price)?"""
from itertools import product
PRICE = 150
led = {'Rafeeq': {'cash': 0, 'torch': 1}, 'Biju': {'cash': 0, 'torch': 0}}
def pay(a, b, amt): led[a]['cash'] -= amt; led[b]['cash'] += amt
def give(a, b): led[a]['torch'] -= 1; led[b]['torch'] += 1
pay('Biju', 'Rafeeq', 500); give('Rafeeq', 'Biju')   # buys torch with ₹500 note
pay('Rafeeq', 'Biju', 350)                           # ₹350 change
pay('Biju', 'Rafeeq', 150)                           # "exact change" ₹150
pay('Rafeeq', 'Biju', 500)                           # gives back the ₹500 note
val = {p: d['cash'] + d['torch']*PRICE for p, d in led.items()}
print(led, val)
assert sum(d['cash'] for d in led.values()) == 0
assert led['Rafeeq'] == {'cash': -200, 'torch': 0}
loss = PRICE - val['Rafeeq']
assert loss == 350 and val['Biju'] == 350
print('ANSWER: Rafeeq lost ₹350 (₹200 cash + ₹150 torch) = the change he never took back')
