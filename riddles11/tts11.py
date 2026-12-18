import sys; sys.path.insert(0,'/home/claude/pz'); sys.path.insert(0,'/home/claude'); sys.path.insert(0,'/home/claude/riddles11')
from pz import voice, wav_dur
from script11 import B, SPK
tot=0
for b in B:
    w=voice(b['ml'], SPK[b['spk']]); d=wav_dur(w); tot+=d
print('speech', round(tot,1), 'beats', len(B))
timers=sum(b.get('timer',0) for b in B)
gaps=sum(0.6 if (b.get('timer') or b.get('ans')) else 0.18 for b in B)+sum(b.get('post',0) for b in B)
print('est total', round(tot+timers+gaps+0.6+0.35*6,1))
