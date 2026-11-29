"""Detective Arjun ep 2: The Wedding Gold - check the clues leave exactly ONE suspect."""
SUS = {
 'Kunjamma (COOK)':        dict(inside=True, saw_key=True,  feet='barefoot',   photo_alibi_fake=False),
 'Anu (COUSIN)':           dict(inside=True, saw_key=True,  feet='barefoot',   photo_alibi_fake=False),
 'Babu (DECORATOR)':       dict(inside=True, saw_key=False, feet='grey socks', photo_alibi_fake=False),
 'Shibu (PHOTOGRAPHER)':   dict(inside=True, saw_key=True,  feet='black socks', photo_alibi_fake=True),
}
CLUES = {
 'C1 main switch (inside the house) turned off by hand': lambda s: s['inside'],
 'C2 key taken from behind the clock -> knew the hiding spot': lambda s: s['saw_key'],
 'C3 print in powder = foot in socks': lambda s: 'socks' in s['feet'],
 'C4 10:05 photo shows lights ON during the blackout = fake alibi': lambda s: s['photo_alibi_fake'],
}
for c, f in CLUES.items(): print(c, '->', [n for n, s in SUS.items() if f(s)])
left = [n for n, s in SUS.items() if all(f(s) for f in CLUES.values())]
print('FITS ALL:', left); assert len(left) == 1
# the physical clues alone (key spot + socks) must already be unique
assert len([n for n, s in SUS.items() if s['saw_key'] and 'socks' in s['feet']]) == 1
print('OK culprit =', left[0])
