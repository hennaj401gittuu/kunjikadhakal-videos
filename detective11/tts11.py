import sys
sys.path.insert(0, '/home/claude'); sys.path.insert(0, '/home/claude/pz'); sys.path.insert(0, '/home/claude/det11')
from pz import voice, wav_dur
from script11 import B, SPK
tot = 0
for b in B:
    w = voice(b['ml'], SPK[b['spk']]); d = wav_dur(w); tot += d + 0.18 + b.get('timer', 0) + b.get('post', 0) + (0.95 if (b.get('timer') or b.get('ans')) else 0)
    print(b['id'], round(d, 2), flush=True)
print('EST TOTAL', round(tot + 1.1, 1), len(B))
