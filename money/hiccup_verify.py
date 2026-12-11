"""Uniqueness check for the tea-shop story riddle (11 Dec 2026, run B): Ravi asks for water, Moideen bangs the table
and shouts, Ravi is startled, then smiles, says thanks, refuses the water ('no need now') and leaves happy.
Every explanation is listed with the stated fact that rules it out."""
FACTS = {'strangers', 'no_fight', 'not_angry', 'not_a_joke', 'refused_water_after', 'happy_after', 'startled'}
WAYS = {
    'Ravi was thirsty': 'refused_water_after',            # a thirsty man would drink the offered glass
    'Moideen was angry / rude': 'not_angry',
    'they were fighting': 'no_fight',
    'friends playing a prank': 'strangers',
    'a joke / TV prank': 'not_a_joke',
    'Ravi was scared off': 'happy_after',                 # he thanked him and left happy
    'Moideen killed a fly / chased a dog': 'refused_water_after',  # would not remove the need for water
    'Ravi had hiccups; the sudden fright stopped them': None,
}
ok = [w for w, f in WAYS.items() if f is None or f not in FACTS]
print(ok); assert ok == ['Ravi had hiccups; the sudden fright stopped them']
print('UNIQUE ANSWER OK')
