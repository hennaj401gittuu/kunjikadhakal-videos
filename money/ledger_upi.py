"""The Fake Change Note: Vasu (fan shop) starts the morning with no cash. Joby buys a ₹1500 fan, sends ₹2000 by phone (UPI)
and asks for ₹500 back in cash. Vasu sends ₹500 by phone to neighbour Kunjamma (bakery) and takes a ₹500 note from her,
gives that note to Joby as change. Evening: Joby returns - the note is FAKE. Vasu takes the fake back and pays Joby a real ₹500
from his pocket. Kunjamma says 'that note is not mine'. How much did Vasu lose in total? (fan valued at its price ₹1500)"""
FAN = 1500
bank = {'Vasu': 0, 'Joby': 0, 'Kunjamma': 0}      # phone/UPI money
cash = {'Vasu': 0, 'Joby': 0, 'Kunjamma': 0}      # real notes
fake = {'Vasu': 0, 'Joby': 0, 'Kunjamma': 1}      # the fake ₹500 note (worth 0)
fan = 'Vasu'
def send(a, b, n): bank[a] -= n; bank[b] += n
def give(a, b, n): cash[a] -= n; cash[b] += n
def gfake(a, b): assert fake[a]; fake[a] -= 1; fake[b] += 1
fan = 'Joby'; send('Joby', 'Vasu', 2000)            # buys fan, pays 2000 by phone
send('Vasu', 'Kunjamma', 500); gfake('Kunjamma', 'Vasu')   # 500 by phone for a "500 note"
gfake('Vasu', 'Joby')                                # change to Joby
gfake('Joby', 'Vasu'); give('Vasu', 'Joby', 500)      # Joby returns it, gets real 500
start = {'Vasu': FAN, 'Joby': 0, 'Kunjamma': 0}
net = {p: bank[p] + cash[p] + (FAN if fan == p else 0) - start[p] for p in bank}
print(bank, cash, fake, net)
assert sum(net.values()) == 0
assert net == {'Vasu': -500, 'Joby': 0, 'Kunjamma': 500}
print('ANSWER: Vasu lost ₹500 (got 2000-500 = 1500 for the 1500 fan, then paid a real 500 for the fake). Kunjamma +500, Joby 0')
