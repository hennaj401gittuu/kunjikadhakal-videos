"""Ep 5 case check: exactly one suspect fits every clue."""
THEFT = 8*60 + 40                       # mirrored clock 3:20 -> 12:00 - 3:20
mh, mm = 3, 20; real = (12*60 - (mh*60 + mm)) % (12*60); assert real == THEFT, real
S = {
 'Murugan': dict(dog_knows=True,  where_at_theft='gate with George', can_be_at_office=False),
 'Lakshmi': dict(dog_knows=True,  where_at_theft='claims TV at home (impossible: power cut 8:30-9:30)', can_be_at_office=True, jasmine=True),
 'Biju':    dict(dog_knows=True,  where_at_theft='Munnar Medicals bill 8:40 PM, 40 min away', can_be_at_office=False),
 'Rohan':   dict(dog_knows=False, where_at_theft='guest house', can_be_at_office=True),
}
fit = [n for n, s in S.items() if s['dog_knows'] and s['can_be_at_office']]
print('THEFT 8:40, fits:', fit)
assert fit == ['Lakshmi']
