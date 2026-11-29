"""3 switches outside a closed room, 1 old (incandescent) bulb inside, enter ONCE.
Each switch gets a history before entry: OFF (never on), LONG_OFF (on 10 min then off),
LONG_ON (on 10 min, still on), SHORT_ON (switched on just before entering).
Observation of the bulb on entry: (lit, warm). Brute force all strategies.
1) with only sight (lit) no strategy works  2) with touch (lit, warm) strategies exist,
and every working one uses heat (a switch that was on long and then turned off, or on long vs short)."""
import itertools
H = ('OFF', 'LONG_OFF', 'LONG_ON', 'SHORT_ON')
def obs(h, touch):
    lit = h in ('LONG_ON', 'SHORT_ON'); warm = h in ('LONG_OFF', 'LONG_ON')
    return (lit, warm) if touch else (lit,)
def works(strat, touch):
    return len({obs(h, touch) for h in strat}) == 3   # each possible bulb switch gives a different view
S = list(itertools.product(H, repeat=3))
sight = [s for s in S if works(s, False)]
touch = [s for s in S if works(s, True)]
assert not sight, 'should be impossible by sight alone'
assert touch and all(('LONG_OFF' in s) or ('LONG_ON' in s) for s in touch)
assert ('LONG_OFF', 'SHORT_ON', 'OFF') in touch
print('sight-only strategies:', len(sight), '| with warmth:', len(touch), '-> answer uses the bulb\'s HEAT')
print('ANSWER: switch 1 ON for 10 min, then OFF; switch 2 ON; go in. Lit = 2, off but warm = 1, off and cold = 3')
