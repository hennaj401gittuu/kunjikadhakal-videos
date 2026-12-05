"""Story riddle check: who can truthfully call Rahul 'my son'?  Facts: Rahul has exactly one father (Mohanan, in Ward 5),
no stepfather, not adopted; the surgeon is not Mohanan (Mohanan is in the ward) and is not lying; 'son' is literal."""
rels = {  # relation of surgeon to Rahul -> (says 'my son' truthfully?, allowed by the facts?)
 'father (Mohanan)': (True, False),       # he is in Ward 5, not in the OT
 'second father': (True, False),          # only ONE father
 'stepfather': (True, False),             # no stepfather
 'adoptive parent': (True, False),        # not adopted
 'mother': (True, True),
 'grandparent': (False, True),            # would say grandson
 'uncle/aunt': (False, True),             # nephew
 'brother/sister': (False, True),
 'stranger': (False, True),               # would be lying
}
ok = [r for r, (says, allowed) in rels.items() if says and allowed]
print('answers:', ok); assert ok == ['mother']
