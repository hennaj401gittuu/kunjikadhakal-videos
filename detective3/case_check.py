"""Detective Arjun ep 3: The School Trophy - check the clues leave exactly ONE suspect.
Facts: office locked 8:00 PM; rain from 8:45; glass broken at 9:00 (crash heard by the watchman, the tea vendor and the music students)."""
SUS = {
 'Kunjappan (WATCHMAN)':     dict(knows_code=True,  crossed_mud_after_845=True,  at_office_9pm_possible=False),  # at the gate with Mammu, 200 m away
 'Latha (MUSIC TEACHER)':    dict(knows_code=True,  crossed_mud_after_845=False, at_office_9pm_possible=True),   # left the music room 8:50-9:05 'for water' - but indoor route only, dry sandals
 'Sajeev (PT TEACHER)':      dict(knows_code=True,  crossed_mud_after_845=True,  at_office_9pm_possible=True),   # 'never left the shed' - fresh mud on boots
 'Vinod (CANTEEN)':          dict(knows_code=False, crossed_mud_after_845=True,  at_office_9pm_possible=True),
}
CLUES = {
 'C1 glass lies OUTSIDE -> broken from inside, door opened with the spare key (key-box code)': lambda s: s['knows_code'],
 'C2 wet mud + fresh grass print -> crossed the football ground after the 8:45 rain': lambda s: s['crossed_mud_after_845'],
 'C3/C4 no one confirms him elsewhere at 9:00': lambda s: s['at_office_9pm_possible'],
}
for c, f in CLUES.items(): print(c, '->', [n for n, s in SUS.items() if f(s)])
left = [n for n, s in SUS.items() if all(f(s) for f in CLUES.values())]
print('FITS ALL:', left); assert len(left) == 1
for drop in CLUES:   # every clue is needed (no clue is decorative)
    l2 = [n for n, s in SUS.items() if all(f(s) for c, f in CLUES.items() if c != drop)]
    assert len(l2) > 1, drop
print('OK culprit =', left[0])
