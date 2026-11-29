import sys
sys.path.insert(0, '/home/claude/pz')
from wd import build

CASE = dict(
    suspects=[
        dict(name='Gopalan', robe='#2f6fd6', stmt=('not', 'Gopalan'), short='"I didn\'t do it."', mood='sus', cap='bald'),
        dict(name='Lathika', robe='#c2407a', stmt=('did', 'Vinod'), short='"Vinod did it!"', mood='sus', stache=False, cap='bun'),
        dict(name='Vinod', robe='#e08a1e', stmt=('liar', 'Lathika'), short='"Lathika is lying!"', mood='sus'),
    ],
    beats=[
        dict(id='h1', scene='lineup', fail='99% FAIL', ml='ഉത്സവപ്പറമ്പിലെ കൊലയാളി ആരാണ്? തൊണ്ണൂറ്റൊമ്പത് ശതമാനം പേരും ഇത് തെറ്റിക്കും!',
             en='Who is the *KILLER* at the temple festival? *99%* get this wrong!'),
        dict(id='h2', scene='place', place='pooram', ml='ഉത്സവരാത്രി, ക്ഷേത്രത്തിന്റെ ഓഫീസ് മുറിയിൽ, ഉത്സവക്കമ്മിറ്റി സെക്രട്ടറിയെ മരിച്ച നിലയിൽ കണ്ടെത്തി.',
             en='On the *festival night,* the committee *secretary* was found *dead* in the temple office.'),
        dict(id='h3', scene='police', talking=True, ml='പോലീസ് മൂന്നു പേരെ ചോദ്യം ചെയ്തു.', en='Police questioned *three* people.'),
        dict(id='h4', scene='rule', ml='പോലീസിന് ഒരു കാര്യം മാത്രം ഉറപ്പാണ്.', en='Police are sure of just *one* thing...'),
        dict(id='h5', scene='rule', truth=True, truth_dt=0.5, lies=True, lies_dt=1.4,
             ml='ഇവരിൽ ഒരാൾ മാത്രമേ സത്യം പറയുന്നുള്ളൂ. ബാക്കി രണ്ടുപേരും കള്ളം പറയുന്നു.',
             en='Only *ONE* of them tells the *TRUTH.* The other two are *lying.*'),
        dict(id='h6', scene='solo', who=0, pose='chest', mood='sus', bubble="I DIDN'T DO IT!", bubble_col='#1a1a1a',
             ml='ആനയുടെ പാപ്പാൻ ഗോപാലൻ പറഞ്ഞു, ഞാനല്ല കൊന്നത്.', en='Mahout *Gopalan* said: "*I* didn\'t do it."'),
        dict(id='h7', scene='solo', who=1, pose='point', mood='angry', bubble='VINOD DID IT!', bubble_col='#e8283c',
             ml='പൂക്കച്ചവടക്കാരി ലതിക പറഞ്ഞു, വിനോദാണ് കൊന്നത്.', en='Flower seller *Lathika* said: "*Vinod* did it!"'),
        dict(id='h8', scene='solo', who=2, pose='shrug', mood='sus', bubble='LATHIKA IS LYING!',
             ml='ചെണ്ടക്കാരൻ വിനോദ് പറഞ്ഞു, ലതിക കള്ളം പറയുകയാണ്.', en='Drummer *Vinod* said: "*Lathika* is lying!"'),
        dict(id='h9', scene='summary', ml='ഒരാൾ മാത്രം സത്യം. ഒരാൾ മാത്രം കൊലയാളി. ആരാണത്?', en='Only one tells the *truth.* Who is the *killer?*'),
        dict(id='h10', scene='summary', typing=True, follow=True, type_dt=0.3,
             ml='ഉത്തരം കമന്റിൽ ടൈപ്പ് ചെയ്യൂ. ഉത്തരം അറിയാൻ ഫോളോ ചെയ്യൂ!',
             en='Type *ANSWER* in the comments! *Follow* for the answer!', post=1.5),
    ])

if __name__ == '__main__':
    tl, ans = build(CASE, '/home/claude/pz/out', 'Temple_Festival_Mystery_Short', stills='stills' in sys.argv)
    print('TOTAL', round(tl.end, 1), 'ANSWER', ans)
