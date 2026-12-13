"""Ep 9 case check: exactly one suspect fits every clue (Aranmula kannadi swapped for a glass mirror, Mattancherry antique shop)."""
# times in minutes after midnight
PHOTO_REAL, PHOTO_FAKE = 11*60, 16*60          # 11 AM: one lamp reflection (metal) / 4 PM: two (glass)
LUNCH = (13*60, 14*60 + 30)                    # Ibrahim away, key in the counter drawer; otherwise he sits beside the case
window = (max(PHOTO_REAL, LUNCH[0]), min(PHOTO_FAKE, LUNCH[1]))
assert window == (780, 870)
LINING_CLEAN = True                            # white velvet lining has no black marks
TOLD_STAFF = 'stolen'                          # fake moved into Meenu's bag before staff arrived; staff told only 'stolen'
def present(intervals, w=window):              # minutes inside the window when the person could be at the case alone or not
    return sum(max(0, min(b, w[1]) - max(a, w[0])) for a, b in intervals)
S = {
 'Vivek':   dict(at_shop=[(780, 870)], black_hands=True,  knew_glass=False),
 'Rukhiya': dict(at_shop=[],          black_hands=False, knew_glass=False),   # left 1:00, school register 1:20-2:10, bus 20 min -> back 2:30
 'Joseph':  dict(at_shop=[(780, 810), (840, 870)], black_hands=False, knew_glass=True),  # bank slip 1:40, out 1:30-2:00
}
# Rukhiya: register in 13:20, out 14:10; bus 20 min each way
assert 13*60 + 20 - 20 >= LUNCH[0] and 14*60 + 10 + 20 >= LUNCH[1]
fit = []
for n, s in S.items():
    could = present(s['at_shop']) > 0 and not (s['black_hands'] and LINING_CLEAN)
    if could and s['knew_glass'] and TOLD_STAFF == 'stolen': fit.append(n)
    print(n, 'opportunity' if present(s['at_shop']) else 'away', 'black-hands' if s['black_hands'] else '', 'KNEW GLASS' if s['knew_glass'] else '')
# even without the slip of the tongue, opportunity + clean hands leaves only Joseph
opp = [n for n, s in S.items() if present(s['at_shop']) > 0 and not (s['black_hands'] and LINING_CLEAN)]
print('opportunity + clean hands:', opp, ' guilty knowledge:', fit); assert opp == ['Joseph'] and fit == ['Joseph']
