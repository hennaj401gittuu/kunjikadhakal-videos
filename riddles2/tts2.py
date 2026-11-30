import sys; sys.path.insert(0,'/home/claude/pz'); sys.path.insert(0,'/home/claude')
from pz import voice, wav_dur
from script2 import B, SPK
tot=0
for b in B:
    w=voice(b['ml'], SPK[b['spk']]); d=wav_dur(w); tot+=d; print(b['id'], b['sec'], round(d,1), flush=True)
print('SPEECH', round(tot,1))
