"""Ep 7 case check: exactly one suspect fits every clue (Hamsa's tea shop lottery ticket)."""
lit, burn_full, burnt = 22*60, 8*60, 0.5          # coil lit 10 PM, burns 8 h, found half burnt (rest soaked by the fallen jug)
theft = (lit + int(burn_full*burnt)) % (24*60); assert theft == 2*60   # 2:00 AM
GAP = 25                                          # cm between the bars after one rusty bar was pulled out
BANNER = 20*60                                    # banner hung behind the shop at 8 PM; status photo shows it
photo = 2*60 + 14
S = {
 'Suresh':  dict(width=19, saw_drawer=True, at_theft='railway platform, Mangala Express 2:00 (station master saw him)', alibi_ok=True),
 'Fathima': dict(width=17, saw_drawer=True, at_theft='hospital 1:30-4:10 (register)', alibi_ok=True),
 'Kunjumon':dict(width=38, saw_drawer=True, at_theft='says home asleep', alibi_ok=False),
 'Shameer': dict(width=18, saw_drawer=True, at_theft='says home in Mavoor 10 km away; status 2:14 shows banner behind shop', alibi_ok=False),
}
assert photo > BANNER - 24*60 and abs(photo - theft) < 30
fit = [n for n, s in S.items() if s['width'] < GAP and s['saw_drawer'] and not s['alibi_ok']]
print('THEFT 2:00 AM, fits:', fit); assert fit == ['Shameer']
