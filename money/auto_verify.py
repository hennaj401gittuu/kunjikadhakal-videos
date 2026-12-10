"""Uniqueness check for the deaf-auto-driver story riddle: every way Babu could have learned the destination
is listed; the stated facts must rule out all but one."""
FACTS = {'wrote_nothing', 'pointed_nothing', 'no_map', 'never_saw_face', 'only_two_people', 'said_destination_aloud',
         'auto_went_exactly_there', 'sasi_silent_after_gesture'}
WAYS = {   # explanation -> fact that rules it out (None = consistent with every fact)
    'read a written address': 'wrote_nothing',
    'followed Sasi pointing the way': 'pointed_nothing',
    'saw a map on a phone': 'no_map',
    'read Sasi\'s lips': 'never_saw_face',
    'someone else told him': 'only_two_people',
    'guessed / went to the station by chance': 'auto_went_exactly_there',  # 'exactly' = the one place said, not a default
    'heard Sasi say the destination (he can hear)': None,
}
ok = [w for w, f in WAYS.items() if f is None or f not in FACTS]
print(ok); assert ok == ['heard Sasi say the destination (he can hear)']
print('UNIQUE ANSWER OK')
