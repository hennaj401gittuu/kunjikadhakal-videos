"""Ep 10 case check: exactly one suspect fits every clue (diamond necklace, Vagamon hill bungalow, Mariamma's 75th birthday)."""
RAIN = (20*60, 21*60)                    # heavy rain 8:00-9:00 PM only
BOX_LAST_SEEN, MISSING = 20*60, 21*60 + 30   # necklace back in the box at 8:00 / found missing 9:30
WINDOW = (BOX_LAST_SEEN, MISSING)
WINDOW_OPENED = (RAIN[1], MISSING)       # floor dry -> window opened after the rain, no mud -> nobody came in through it: insider
MELODY = 'new-tune'                      # the parrot copied a phone ringtone it had never made before tonight
S = {
 # busy = intervals proven by an independent trace; ring = phone ringtone; box = could reach the room
 'Kuriachan': dict(busy=[(20*60, 21*60 + 30)], ring='bell',  lied=False),  # palpayasam needs constant stirring; pot bottom not burnt
 'Leela':     dict(busy=[(20*60, 21*60 + 30)], ring='buzz',  lied=False),  # BP machine log every 15 min beside Chacko
 'Paulson':   dict(busy=[],                    ring='new-tune', lied=True),  # ground under his car is DRY -> parked before 8:00, not 9:20
}
def car_arrival(ground_dry): return 'before 20:00' if ground_dry else 'after the rain started'
assert car_arrival(True) == 'before 20:00'
def free(p): return not any(a <= WINDOW[0] and b >= WINDOW[1] for a, b in S[p]['busy'])
opp = [p for p in S if free(p)]; tune = [p for p in S if S[p]['ring'] == MELODY]; lie = [p for p in S if S[p]['lied']]
print('free in the window:', opp, '| ringtone match:', tune, '| lied about arrival:', lie)
assert opp == tune == lie == ['Paulson']
# BP log: 15-minute gaps are too short to leave Chacko (wheelchair, upstairs), cross the hall and come back unseen, and all readings are there
log = [20*60 + 15*k for k in range(0, 7)]; assert log[0] == WINDOW[0] and log[-1] == WINDOW[1]
print('CULPRIT: Paulson')
