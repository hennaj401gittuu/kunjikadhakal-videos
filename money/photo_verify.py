"""Story riddle check: list candidate explanations and the story facts that rule each out. Exactly one must survive."""
facts = {'present_every_wedding', 'stands_in_front_of_couple', 'not_hiding', 'not_cut_out', 'face_not_covered', 'in_no_photo'}
cands = {
 'he hid behind others':            {'not_hiding', 'stands_in_front_of_couple'},
 'he was cut/edited out':           {'not_cut_out'},
 'face covered / unrecognisable':   {'face_not_covered'},
 'he never actually went':          {'present_every_wedding'},
 'he stood far at the back':        {'stands_in_front_of_couple'},
 'he is the photographer (behind the camera, in front of the couple)': set(),
}
surv = [c for c, kill in cands.items() if not (kill & facts)]
print(surv); assert len(surv) == 1 and 'photographer' in surv[0]
