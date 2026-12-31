"""Zero Wages: Mathai has 40 coconut trees. Deal with climber Kuttan: +Rs 30 for every tree he climbs, Rs 50 fine for every
tree he skips. Every tree is either climbed or skipped. At the end nobody owes anybody anything. How many trees did he climb?
Brute-force ledger over every possible split."""
TREES, PAY, FINE = 40, 30, 50
sols = []
for c in range(TREES + 1):
    led = {'Kuttan': 0, 'Mathai': 0}
    for tree in range(TREES):
        if tree < c: led['Mathai'] -= PAY; led['Kuttan'] += PAY        # climbed: Mathai pays 30
        else:        led['Kuttan'] -= FINE; led['Mathai'] += FINE      # skipped: Kuttan pays 50 fine
    if led['Kuttan'] == 0 and led['Mathai'] == 0: sols.append(c)
print('solutions', sols)
assert sols == [25]
print('ANSWER: 25 trees climbed (25x30 = 750 = 15x50 fine)')
