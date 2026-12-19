"""Brute force for the 'two guards, lying days' logic riddle (Kandupidi 19 Dec 2026).
Kuttan lies on Mon/Tue/Wed (truth otherwise); Basheer lies on Thu/Fri/Sat (truth otherwise); both truthful on Sunday.
Both say: "Yesterday was one of my lying days." Which day is today? Expected: Thursday only."""
DAYS = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
LIE = {'Kuttan': {'Mon', 'Tue', 'Wed'}, 'Basheer': {'Thu', 'Fri', 'Sat'}}

def consistent(g, i):
    today, yday = DAYS[i], DAYS[(i - 1) % 7]
    claim = yday in LIE[g]               # "yesterday was my lying day"
    says_truth = today not in LIE[g]
    return claim == says_truth           # truthful day -> claim true; lying day -> claim false

def solve():
    return [DAYS[i] for i in range(7) if consistent('Kuttan', i) and consistent('Basheer', i)]

if __name__ == '__main__':
    for g in LIE: print(g, [DAYS[i] for i in range(7) if consistent(g, i)])
    print('ANSWER', solve())
