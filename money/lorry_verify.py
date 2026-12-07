"""Uniqueness check for the 'Saji's black lorry' story riddle (7 Dec 2026).
Stated facts: F1 black lorry on Thamarassery ghat road; F2 all its lights are off; F3 no street lamps;
F4 no moon; F5 woman in an all-black saree crosses; F6 Saji sees her from far and stops slowly;
F7 no torch; F8 nothing shiny/reflective on her; F9 no special (night-vision) glasses; F10 his eyes are normal.
Nothing in the story says it is night."""
cands = {
 'the lorry lights were really on':          {'F2'},
 'street lamps lit the road':                {'F3'},
 'bright moonlight':                         {'F4'},
 'her saree had reflective / shiny parts':    {'F5', 'F8'},
 'Saji had a torch':                         {'F7'},
 'night-vision glasses':                     {'F9'},
 'cat-like super eyesight':                  {'F10'},
 'he heard her, not saw her':                {'F6'},
 'it was DAYTIME (noon) - no lights needed': set(),
}
ok = [c for c, bad in cands.items() if not bad]
for c, bad in cands.items(): print(('OK   ' if not bad else 'FAIL ') + c, sorted(bad))
assert len(ok) == 1, ok
print('UNIQUE ANSWER:', ok[0])
