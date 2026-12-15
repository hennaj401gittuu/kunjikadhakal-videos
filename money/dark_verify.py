"""Uniqueness check for the reading-in-the-dark story riddle (15 Dec 2026, run C). Every explanation with the stated fact that rules it out."""
FACTS = {'midnight', 'power_cut', 'cannot_see_own_hand', 'no_candle', 'no_torch', 'no_phone', 'no_moonlight', 'paper_pages_turning', 'book_opened_first_time', 'really_reading'}
WAYS = {
    'it was daytime': 'midnight', 'the lamp was on': 'power_cut', 'candle': 'no_candle', 'torch': 'no_torch', 'phone light': 'no_phone',
    'moonlight from the window': 'no_moonlight', 'eyes got used to the dark': 'cannot_see_own_hand', 'e-reader / glowing screen': 'paper_pages_turning',
    'knew the story by heart': 'book_opened_first_time', 'made the story up / lied': 'really_reading',
    'Braille book, read with the fingers (Vishnu is blind)': None,
}
ok = [w for w, f in WAYS.items() if f is None or f not in FACTS]
print(ok); assert len(ok) == 1 and 'Braille' in ok[0]
print('UNIQUE ANSWER OK')
