"""Truth-teller / liar logic riddle: Raju and Biju each ALWAYS tell the truth or ALWAYS lie.
Raju says: "We are BOTH liars." Biju says nothing. What is each? Brute force over all 4 worlds -> must be unique."""
from itertools import product
def worlds():
    out = []
    for raju_truthful, biju_truthful in product((True, False), repeat=2):
        claim = (not raju_truthful) and (not biju_truthful)      # "we are both liars"
        if claim == raju_truthful:                              # truth-teller's claim true, liar's claim false
            out.append((raju_truthful, biju_truthful))
    return out
def solve(): return worlds()
if __name__ == '__main__':
    s = solve(); print('consistent worlds (raju_truthful, biju_truthful):', s); assert s == [(False, True)]
