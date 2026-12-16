"""Uniqueness check for the chess-village story riddle (16 Dec 2026, run B).
1) brute force: if the two men ever play each other, both cannot have 5/5 wins. 2) loopholes ruled out by stated facts."""
import itertools
N = 5; ok = []
for k in range(N + 1):                     # k = games played against each other that day
    for res in itertools.product('RBD', repeat=k):
        r = res.count('R') + (N - k); b = res.count('B') + (N - k)   # best case: every other game is won
        if r == N and b == N: ok.append(k)
print('possible number of games against EACH OTHER:', ok); assert ok == [0]
FACTS = {'nobody_lies', 'no_draws', 'no_cheating', 'same_day', 'each_game_one_against_one'}
WAYS = {'one of them lied': 'nobody_lies', 'draws counted as wins': 'no_draws', 'a trick / cheating': 'no_cheating',
        'won on different days': 'same_day', 'they were one team': 'each_game_one_against_one',
        'they did not play each other, each had other opponents': None}
left = [w for w, f in WAYS.items() if f not in FACTS]
print(left); assert len(left) == 1
print('UNIQUE ANSWER OK')
