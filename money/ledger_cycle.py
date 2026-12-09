"""The Red Bicycle: Kunjappan sells his own old red bicycle to Biju for 2000, Biju sells it to Leela for 2500,
Kunjappan buys it back from Leela for 3000. How much did Kunjappan lose overall? Track every rupee and the bicycle."""
cash = {'Kunjappan': 0, 'Biju': 0, 'Leela': 0}
owner = 'Kunjappan'
def sell(seller, buyer, price):
    global owner
    assert owner == seller
    cash[buyer] -= price; cash[seller] += price; owner = buyer
sell('Kunjappan', 'Biju', 2000)
sell('Biju', 'Leela', 2500)
sell('Leela', 'Kunjappan', 3000)
assert owner == 'Kunjappan'          # he ends with the same bicycle he started with
assert sum(cash.values()) == 0       # money only moved between the three
print(cash)
assert cash == {'Kunjappan': -1000, 'Biju': 500, 'Leela': 500}
print('ANSWER: Kunjappan lost ₹1000 (got 2000, paid 3000, same bicycle back); Biju +500, Leela +500')
