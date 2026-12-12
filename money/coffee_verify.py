"""Uniqueness check for the coffee story riddle (12 Dec 2026, run A). Every explanation with the stated fact that rules it out."""
FACTS = {'cups_identical', 'no_mark', 'still_hot', 'never_saw_kitchen', 'served_without_sugar', 'he_added_sugar', 'not_drunk_before_fly'}
WAYS = {
    'recognised a chip/mark on the cup': 'no_mark',
    'different cup design': 'cups_identical',
    'new coffee would be hotter / old one cooled': 'still_hot',
    'saw Babu through the kitchen door': 'never_saw_kitchen',
    'level was lower (he had drunk some)': 'not_drunk_before_fly',
    'it tasted sweet: he had already added sugar, a new coffee comes unsweetened': None,
}
ok = [w for w, f in WAYS.items() if f is None or f not in FACTS]
print(ok); assert len(ok) == 1 and 'sweet' in ok[0]
assert 'served_without_sugar' in FACTS and 'he_added_sugar' in FACTS   # the needed clue is stated on screen
print('UNIQUE ANSWER OK')
