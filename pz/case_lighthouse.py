import sys
sys.path.insert(0, '/home/claude/pz')
from wd import build

TL, LL = '2 TRUTHS ✓', '1 LIE ✕'
CASE = dict(
    n_true=2,
    suspects=[
        dict(name='Babu', robe='#2f6fd6', stmt=('did', 'Kumar'), short='"Kumar did it!"', mood='sus'),
        dict(name='Ancy', robe='#d6336c', stmt=('not', 'Kumar'), short='"Kumar didn\'t do it."', mood='sus', stache=False, cap='bun'),
        dict(name='Kumar', robe='#e08a1e', stmt=('liar', 'Ancy'), short='"Ancy is lying."', mood='sus', cap='police'),
    ],
    beats=[
        dict(id='h1', scene='lineup', fail='99% FAIL', ml='ലൈറ്റ്ഹൗസിലെ കൊലയാളി ആരാണ്? തൊണ്ണൂറ്റൊമ്പത് ശതമാനം പേരും ഇത് തെറ്റിക്കും!',
             en='Who is the *KILLER* at the lighthouse? *99%* get this wrong!'),
        dict(id='h2', scene='place', place='lighthouse', ml='കൊല്ലം തങ്കശ്ശേരിയിൽ, രാത്രി ലൈറ്റ്ഹൗസ് കാവൽക്കാരനെ അദ്ദേഹത്തിന്റെ കുടിലിൽ മരിച്ച നിലയിൽ കണ്ടെത്തി.',
             en='At Thangassery, the *lighthouse keeper* was found *dead* in his hut.'),
        dict(id='h3', scene='police', talking=True, ml='പോലീസ് മൂന്നു പേരെ ചോദ്യം ചെയ്തു.', en='Police questioned *three* people.'),
        dict(id='h4', scene='rule', truth_label=TL, lies_label=LL, ml='പോലീസിന് ഒരു കാര്യം മാത്രം ഉറപ്പാണ്.', en='Police are sure of just *one* thing...'),
        dict(id='h5', scene='rule', truth_label=TL, lies_label=LL, truth=True, truth_dt=0.5, lies=True, lies_dt=1.4,
             ml='ഇവരിൽ ഒരാൾ മാത്രമേ കള്ളം പറയുന്നുള്ളൂ. ബാക്കി രണ്ടുപേരും സത്യം പറയുന്നു.',
             en='Only *ONE* of them is *LYING.* The other two tell the *truth.*'),
        dict(id='h6', scene='solo', who=0, pose='point', mood='angry', bubble='KUMAR DID IT!', bubble_col='#e8283c',
             ml='മീൻപിടുത്തക്കാരൻ ബാബു പറഞ്ഞു, കുമാർ ആണ് കൊന്നത്.', en='Fisherman *Babu* said: "*Kumar* did it!"'),
        dict(id='h7', scene='solo', who=1, pose='chest', mood='sus', bubble="KUMAR DIDN'T!", bubble_col='#1a1a1a',
             ml='ചായക്കടക്കാരി ആൻസി പറഞ്ഞു, കുമാർ കൊന്നിട്ടില്ല.', en='Tea-stall owner *Ancy* said: "*Kumar* didn\'t do it."'),
        dict(id='h8', scene='solo', who=2, pose='shrug', mood='sus', bubble='ANCY IS LYING!',
             ml='രാത്രി കാവൽക്കാരൻ കുമാർ പറഞ്ഞു, ആൻസി കള്ളം പറയുകയാണ്.', en='Night guard *Kumar* said: "*Ancy* is lying."'),
        dict(id='h9', scene='summary', rule_label='ONLY 1 IS LYING', pre=0.3, ml='ഒരാൾ മാത്രം കള്ളം. ഒരാൾ മാത്രം കൊലയാളി. ആരാണത്?', en='Only one is *lying.* Who is the *killer?*'),
        dict(id='h10', scene='summary', rule_label='ONLY 1 IS LYING', typing=True, follow=True, type_dt=0.3,
             ml='ഉത്തരം കമന്റിൽ ടൈപ്പ് ചെയ്യൂ. കൂടുതൽ രഹസ്യങ്ങൾക്കായി ഫോളോ ചെയ്യൂ!',
             en='Type *ANSWER* in the comments! *Follow* for more mysteries!', post=1.5),
    ])

if __name__ == '__main__':
    tl, ans = build(CASE, '/home/claude/pz/out', 'KP_Thangassery_Lighthouse_Mystery_Mini', stills='stills' in sys.argv)
    print('TOTAL', round(tl.end, 1), 'ANSWER', ans)
