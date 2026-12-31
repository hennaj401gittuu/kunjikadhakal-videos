"""Check the parrot story riddle has exactly ONE explanation consistent with every stated fact."""
FACTS = {
 'hamsa_truthful': 'Hamsa told no lie: the parrot repeats every word it HEARS',
 'heard_words': 'Kunjamma talked + sang to it daily and the TV was on, for a month, near the cage',
 'silent': 'in one month it said not a single word',
 'real_healthy': 'it is a real parrot (not a toy), eats well and plays',
}
CANDIDATES = {
 'parrot is deaf':                       dict(hamsa_truthful=True,  heard_words=True,  silent=True, real_healthy=True, hears=False),
 'Hamsa lied / cheated':                 dict(hamsa_truthful=False),
 'toy / fake parrot':                    dict(real_healthy=False),
 'parrot is sick or dead':               dict(real_healthy=False),
 'nobody spoke near it':                 dict(heard_words=False),
 'Kunjamma is mute':                     dict(heard_words=False),
 'parrot needs more time / shy':         dict(hamsa_truthful=False),   # it hears words but does not repeat -> claim false
 'speaks only another language':         dict(hamsa_truthful=False),   # repetition does not need understanding
}
def fits(c):
    if not all(c.get(k, True) for k in FACTS): return False
    # if it hears words and Hamsa is truthful it must repeat them -> contradiction with silent
    return c.get('hears', True) is False
ok = [k for k, c in CANDIDATES.items() if fits(c)]
print('answers:', ok); assert ok == ['parrot is deaf']
