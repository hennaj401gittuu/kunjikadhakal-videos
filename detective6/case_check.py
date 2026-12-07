"""Ep 6 case check: exactly one suspect fits every clue."""
start, timer, left = 9*60, 60, 35
theft = start + (timer - left); assert theft == 9*60 + 25
RAIN = 9*60 + 15; assert theft > RAIN          # wet drip trail -> came from outside after the rain began
ticket = 21*60 + 40; assert ticket - 12*60 == 9*60 + 40
S = {
 'Shaji':    dict(key=True,  knows_switch=True,  where={theft: 'church choir next to Joy'}, free=False),
 'Reshma':   dict(key=True,  knows_switch=True,  where={theft: 'claims home (lie: ticket 21:40 at Bakery Junction)'}, free=True),
 'Nithin':   dict(key=True,  knows_switch=True,  where={theft: 'Ollur delivery 9 km away (customer confirms)'}, free=False),
 'Varghese': dict(key=False, knows_switch=False, where={theft: 'own shop'}, free=True),
}
fit = [n for n, s in S.items() if s['key'] and s['knows_switch'] and s['free']]
print('THEFT 9:25, fits:', fit); assert fit == ['Reshma']
