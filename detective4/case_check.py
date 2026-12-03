"""Detective Arjun ep 4: The Houseboat Cash Box - check the clues leave exactly ONE suspect.
Facts: box hidden in the secret panel at 10:00 PM, found gone at 10:30 PM; Chacko on the front deck the whole half hour.
Turmeric at 9:45: Saramma (curry), Tony (marinated karimeen), Rahul (ate curry with his hands); Sasi's hands black with engine grease."""
SUS = {
 'Sasi (DRIVER)':     dict(knew_panel=True,  turmeric_hands=False, unseen_10_to_1030=True),   # alone at the engine
 'Saramma (COOK)':    dict(knew_panel=True,  turmeric_hands=True,  unseen_10_to_1030=False),  # frying on the deck: Chacko, guests, 3 photos
 'Tony (DECKHAND)':   dict(knew_panel=True,  turmeric_hands=True,  unseen_10_to_1030=True),   # 'fishing' - hook still in packet, 10:15 photo: rod alone
 'Rahul (GUEST)':     dict(knew_panel=False, turmeric_hands=True,  unseen_10_to_1030=False),  # boarded at noon; on the deck with family
}
CLUES = {
 'C1 nothing else touched -> thief knew the secret panel': lambda s: s['knew_panel'],
 'C2 yellow turmeric fingermark (grease hands would leave black)': lambda s: s['turmeric_hands'],
 'C3/C4 not seen by anyone between 10:00 and 10:30 (fake fishing alibi, photos)': lambda s: s['unseen_10_to_1030'],
}
for c, f in CLUES.items(): print(c, '->', [n for n, s in SUS.items() if f(s)])
left = [n for n, s in SUS.items() if all(f(s) for f in CLUES.values())]
print('FITS ALL:', left); assert len(left) == 1
for drop in CLUES:
    l2 = [n for n, s in SUS.items() if all(f(s) for c, f in CLUES.items() if c != drop)]
    print('without', drop[:3], '->', l2)
print('OK culprit =', left[0])
