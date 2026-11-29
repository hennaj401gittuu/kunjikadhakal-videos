# Ledger for "The Halwa Swap" (Vasu Bakery). Goods valued at their price.
V = dict(cash=0, cake=250, halwa=500); C = dict(cash=250, cake=0, halwa=0)
s = {k: dict(v) for k, v in (('V', V), ('C', C))}
w = lambda x: sum(x.values())
V['cake'] -= 250; C['cake'] += 250          # man buys the cake
C['cash'] -= 250; V['cash'] += 250          # pays 250
C['cake'] -= 250; V['cake'] += 250          # gives the cake back ("plus my 250 = 500")
V['halwa'] -= 500; C['halwa'] += 500        # takes the 500 halwa, walks off
loss = w(s['V']) - w(V); gain = w(C) - w(s['C'])
print('Vasu loss', loss, 'man gain', gain); assert loss == 250 == gain
# the man's claim counts the 250 twice: the 250 cash WAS the payment for that cake
