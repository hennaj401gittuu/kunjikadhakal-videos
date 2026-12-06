"""Two Phones, One Price: Shibu sells two used phones for ₹1200 each; +20% on one, -20% on the other.
Total profit or loss? Search all integer cost prices to prove the answer is unique."""
sols = []
for c1 in range(1, 5000):
    for c2 in range(1, 5000):
        if c1 * 120 == 1200 * 100 and c2 * 80 == 1200 * 100:  # sold at 120% of c1 and 80% of c2
            sols.append((c1, c2))
assert sols == [(1000, 1500)], sols
c1, c2 = sols[0]
cash = {'Shibu': 0}
cash['Shibu'] -= c1 + c2        # what he paid for the two phones
cash['Shibu'] += 1200 + 1200    # what he received
print('costs', c1, c2, 'net', cash['Shibu'])
assert cash['Shibu'] == -100
print('ANSWER: LOSS of ₹100 (bought for 1000 + 1500 = 2500, sold for 2400)')
