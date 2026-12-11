"""Ep 8 case check: exactly one suspect fits every clue (the golden nettipattam, temple office)."""
FIREWORKS = (23*60 + 30, 23*60 + 40)     # 11:30-11:40 PM sound-cracker rehearsal; the lock was smashed with a stone (loud) -> only then
COLOURS_LAST_NIGHT = False               # Madhavan at 8 PM: tonight only sound crackers (ola padakkam), colour shells tomorrow
KEY_HOLDER = 'Madhavan'                  # had the key -> would not need to smash the lock
KNEW_BOX = {'Velappan', 'Sumathi', 'Prakash'}   # in the office at 8 PM when the box was hidden behind the parasols (Sivan at the drum ground)
S = {
 'Sivan':    dict(knew=False, alibi='drum practice with 20 drummers', alibi_proved=True),
 'Velappan': dict(knew=True,  alibi='held the chain of the scared elephant', alibi_proved=True,  evidence='fresh chain marks on both palms'),
 'Sumathi':  dict(knew=True,  alibi='in the crowd at the fireworks', alibi_proved=True, evidence='spark burn holes in her shawl + 20 witnesses'),
 'Prakash':  dict(knew=True,  alibi='watched from terrace 2 km away: saw red, green, gold shells', alibi_proved=False),
}
# Prakash's alibi claims colours -> impossible last night
assert not COLOURS_LAST_NIGHT
S['Prakash']['alibi_lie'] = True
fit = [n for n, s in S.items() if s['knew'] and not s['alibi_proved'] and n != KEY_HOLDER]
print('THEFT 11:30 PM (fireworks noise), fits:', fit); assert fit == ['Prakash']
