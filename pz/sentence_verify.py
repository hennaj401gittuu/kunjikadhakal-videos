"""One-sentence paradox: if Shaji's sentence is TRUE -> dark cell for life; if FALSE -> the lions.
A fate is consistent if applying the rule to the sentence's truth value gives that same fate.
The jailer must free Shaji only if NO fate is consistent. Check candidate sentences: exactly the
'I will be thrown to the lions' sentence leaves no consistent fate."""
FATES = ('cell', 'lions')
def rule(true): return 'cell' if true else 'lions'
CANDS = {
    'I will go to the dark cell': lambda f: f == 'cell',
    'I will be thrown to the lions': lambda f: f == 'lions',
    'I am innocent (false fact)': lambda f: False,
    'The sky is blue (true fact)': lambda f: True,
    'I will not go to the dark cell': lambda f: f != 'cell',
    'I will not be thrown to the lions': lambda f: f != 'lions',
}
def consistent(s): return [f for f in FATES if rule(s(f)) == f]
def free_sentences(): return [k for k, s in CANDS.items() if not consistent(s)]
if __name__ == '__main__':
    for k, s in CANDS.items(): print(k, '->', consistent(s))
    fs = free_sentences(); print('FREE:', fs)
    # 'I will not go to the dark cell' is logically the same claim as 'lions' (only 2 fates) - same answer
    assert set(fs) == {'I will be thrown to the lions', 'I will not go to the dark cell'}
