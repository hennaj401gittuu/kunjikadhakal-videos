"""Uniqueness check, episode 12. The thief had to be in the gallery (window bars, pots untouched), free and unseen during the 10:30-10:40 blackout
(the switch was turned off by hand), and his/her alibi must be true. Power was off in the gallery 10:30-10:40, there is no inverter."""
S = {
 'Gopi':     dict(inside=True, seen_by='Sasi (talking over the wall at the generator shed)'),
 'Nisha':    dict(inside=True, seen_by='Varma + Rajeevan (studio)'),
 'Rajeevan': dict(inside=True, seen_by='Varma + Nisha (stuck on the studio ladder)'),
 'Alex':     dict(inside=True, seen_by=None, video=dict(time='10:35', fan_spinning=True, lamp_on=True)),
}
def power_on(time): return not ('10:30' <= time < '10:40')
def alibi_ok(d):
    if d.get('seen_by'): return True
    v = d.get('video')
    return bool(v) and (v['fan_spinning'] or v['lamp_on']) == power_on(v['time'])
fit = [n for n, d in S.items() if d['inside'] and not alibi_ok(d)]
print(fit); assert fit == ['Alex']; print('UNIQUE CULPRIT OK (+ cutter with the snapped blade tip in his drawer)')
