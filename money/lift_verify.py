"""Uniqueness check for the 'Appu and the lift' story riddle.
Facts stated: F1 lives on floor 10; F2 mornings: lift straight down (presses the LOWEST button);
F3 evenings: lift only to 7, walks 3 floors; F4 rainy days: lift straight to 10; F5 lift not broken;
F6 nobody to visit on 7; F7 not for exercise; F8 always alone in the lift."""
facts = ['F2', 'F3', 'F4', 'F5', 'F6', 'F7', 'F8']
# each candidate explanation: which stated facts does it fail to explain / contradict?
cands = {
 'lift broken above 7':                 {'F5', 'F4'},
 'visits a friend on floor 7':          {'F6', 'F4'},
 'climbs for exercise':                 {'F7', 'F4'},
 'a neighbour presses 10 for him':      {'F8', 'F3'},
 'scared of the lift on high floors':   {'F4', 'F2'},
 'lift skips 8-10 at evening rush':     {'F5', 'F4'},
 'short: can reach button 7 (and the lowest button) but not 10; on rainy days uses his umbrella to press 10': set(),
}
ok = [c for c, bad in cands.items() if not bad]
for c, bad in cands.items(): print(('OK   ' if not bad else 'FAIL ') + c, sorted(bad))
assert len(ok) == 1, ok
print('UNIQUE ANSWER:', ok[0])
