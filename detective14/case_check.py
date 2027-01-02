"""Uniqueness check, episode 14 (Nila Govt. College question paper).
Thief: in the principal's office at 11:05 PM (tower clock in the photo), steel watch on the RIGHT wrist (hand in the photo),
and no true alibi for 11:05 (last night = Amavasi, no moon at all)."""
T = 1105
MOON = False                  # Amavasi (calendar)
S = {
 'Vivek':     dict(watch='R',  alibi=(1032, 1128), proof='university meeting log + controller', needs_moon=False),
 'Sreelatha': dict(watch='L',  alibi=(1800, 2345), proof='wedding reception photos in Thrissur', needs_moon=False),
 'Ayyappan':  dict(watch=None, alibi=None,         proof=None, needs_moon=False),
 'Kunjumon':  dict(watch='R',  alibi=(1030, 1130), proof=None, needs_moon=True),   # 'full moon, no torch needed'
}
def alibi_ok(d):
    if d['alibi'] is None: return False
    if d['needs_moon'] and not MOON: return False      # story impossible
    a, z = d['alibi']; return a <= T <= z and (d['proof'] is not None or not d['needs_moon'])
fit = [n for n, d in S.items() if d['watch'] == 'R' and not alibi_ok(d)]
print(fit); assert fit == ['Kunjumon']
print('UNIQUE CULPRIT OK: Kunjumon (right-wrist watch + moonlight alibi on an Amavasi night)')
