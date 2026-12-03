import sys
sys.path.insert(0, '/home/claude/pz')
from wd import build

CASE = dict(
    suspects=[
        dict(name='Xavier', robe='#2f6fd6', stmt=('honest', 'Nafeesa'), short='"Nafeesa tells the truth."', mood='sus'),
        dict(name='Nafeesa', robe='#8e44ad', stmt=('did', 'Xavier'), short='"Xavier did it!"', mood='sus', stache=False, cap='bun'),
        dict(name='Pradeep', robe='#e08a1e', stmt=('not', 'Nafeesa'), short='"It wasn\'t Nafeesa."', mood='sus'),
    ],
    beats=[
        dict(id='h1', scene='lineup', fail='99% FAIL', ml='ഫോർട്ട് കൊച്ചിയിലെ കൊലയാളി ആരാണ്? തൊണ്ണൂറ്റൊമ്പത് ശതമാനം പേരും ഇത് തെറ്റിക്കും!',
             en='Who is the *KILLER* in Fort Kochi? *99%* get this wrong!'),
        dict(id='h2', scene='place', place='kochinets', ml='ഫോർട്ട് കൊച്ചി കടപ്പുറത്ത്, ചീനവലയുടെ ഉടമയെ, രാത്രി വലപ്പുരയിൽ മരിച്ച നിലയിൽ കണ്ടെത്തി.',
             en='The owner of a *Chinese fishing net* was found *dead* in his net hut at night.'),
        dict(id='h3', scene='police', talking=True, ml='പോലീസ് മൂന്നു പേരെ ചോദ്യം ചെയ്തു.', en='Police questioned *three* people.'),
        dict(id='h4', scene='rule', ml='പോലീസിന് ഒരു കാര്യം മാത്രം ഉറപ്പാണ്.', en='Police are sure of just *one* thing...'),
        dict(id='h5', scene='rule', truth=True, truth_dt=0.5, lies=True, lies_dt=1.6,
             ml='ഇവരിൽ ഒരാൾ മാത്രമേ സത്യം പറയുന്നുള്ളൂ. ബാക്കി രണ്ടുപേരും കള്ളം പറയുന്നു.',
             en='Only *ONE* of them tells the *TRUTH.* The other two are *lying.*'),
        dict(id='h6', scene='solo', who=0, pose='chest', mood='sus', bubble='NAFEESA IS HONEST!', bubble_col='#1a1a1a',
             ml='വലപ്പണിക്കാരൻ സേവ്യർ പറഞ്ഞു, നഫീസ പറയുന്നത് സത്യമാണ്.', en='Net worker *Xavier* said: "*Nafeesa* tells the truth."'),
        dict(id='h7', scene='solo', who=1, pose='point', mood='angry', bubble='XAVIER DID IT!', bubble_col='#e8283c',
             ml='മീൻ പൊരിച്ചു വിൽക്കുന്ന നഫീസ പറഞ്ഞു, സേവ്യർ ആണ് കൊന്നത്.', en='Fish-fry seller *Nafeesa* said: "*Xavier* did it!"'),
        dict(id='h8', scene='solo', who=2, pose='shrug', mood='sus', bubble="NOT NAFEESA!",
             ml='ഓട്ടോ ഡ്രൈവർ പ്രദീപ് പറഞ്ഞു, നഫീസ അല്ല കൊന്നത്.', en='Auto driver *Pradeep* said: "It wasn\'t *Nafeesa.*"'),
        dict(id='h9', scene='summary', pre=0.3, ml='ഒരാൾ മാത്രം സത്യം. ഒരാൾ മാത്രം കൊലയാളി. ആരാണത്?', en='Only one tells the *truth.* Who is the *killer?*'),
        dict(id='h10', scene='summary', typing=True, follow=True, type_dt=0.3,
             ml='ഉത്തരം കമന്റിൽ ടൈപ്പ് ചെയ്യൂ. ഉത്തരം അറിയാൻ ഫോളോ ചെയ്യൂ!',
             en='Type *ANSWER* in the comments! *Follow* for the answer!', post=1.5),
    ])

if __name__ == '__main__':
    tl, ans = build(CASE, '/home/claude/pz/out', 'KP_Fort_Kochi_Net_Mystery_Mini', stills='stills' in sys.argv)
    print('TOTAL', round(tl.end, 1), 'ANSWER', ans)
