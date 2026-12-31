"""Uniqueness check, episode 13 (Fort Kochi Carnival prize money).
Thief: silver glitter on the fingers (dial), in the office unseen some time between 10:05 and 10:45 (paper = 10:00 notices,
Xavier + Jose at the printer until 10:05), and the alibi must be physically possible (high tide covered the beach sand 9:45-11:00)."""
TIDE = (945, 1100)          # beach sand under water (hhmm)
WINDOW = (1005, 1045)
S = {
 'Bennet': dict(glitter=False, place='ticket counter', seen_by='Xavier', span=(1005, 1045)),
 'Jose':   dict(glitter=True,  place='stage tea counter', seen_by='Xavier + Bennet', span=(1005, 1045)),
 'Nizar':  dict(glitter=True,  place='Pappanji scaffold (spotlight)', seen_by='hundreds + videos', span=(930, 1045)),
 'Sherin': dict(glitter=True,  place='beach sand', seen_by=None, span=(1000, 1045)),
}
def possible(d):
    if d['place'] == 'beach sand':                    # claimed to stand on the sand during the high tide?
        a, z = d['span']; return not (a < TIDE[1] and z > TIDE[0])
    return True
def covers(d): return d['span'][0] <= WINDOW[0] and d['span'][1] >= WINDOW[1]
fit = [n for n, d in S.items() if d['glitter'] and not (d['seen_by'] and covers(d) and possible(d))]
print(fit); assert fit == ['Sherin']
assert not possible(S['Sherin'])
print('UNIQUE CULPRIT OK: Sherin (beach alibi impossible in the high tide; money in the costume trunk)')
