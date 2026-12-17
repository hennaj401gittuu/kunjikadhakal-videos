"""Uniqueness check for the coconut-shop story riddle (17 Dec 2026, run A): buys at Rs 20, sells at Rs 10, only loses,
no lottery, no loan, no gift, no other income, honest business - yet after one year he IS a 'lakshaprabhu' (wealth in lakhs).
Wealth can only go DOWN, so he must have started above: a 'kodeeswaran' (crorepati)."""
per_day, days = 2500, 365
loss = (20 - 10)*per_day*days
end = 1_00_00_000 - loss
print('loss', loss, 'left', end); assert 1_00_000 <= end < 1_00_00_000
FACTS = {'no_lottery', 'no_loan', 'no_gift', 'no_other_income', 'every_coconut_loses_10', 'no_cheating'}
WAYS = {'won a lottery': 'no_lottery', 'borrowed': 'no_loan', 'inheritance / someone gave money': 'no_gift', 'another job, husk/shell/oil sales': 'no_other_income',
 'buys two and sells... hidden profit': 'every_coconut_loses_10', 'cheats': 'no_cheating', 'he was a crorepati and LOST money down to lakhs': None}
ok = [w for w, f in WAYS.items() if f is None or f not in FACTS]
assert len(ok) == 1; print('UNIQUE ANSWER OK:', ok[0])
