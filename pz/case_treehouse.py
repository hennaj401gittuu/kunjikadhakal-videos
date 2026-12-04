import sys
sys.path.insert(0, '/home/claude/pz')
from wd import build

CASE = dict(
    suspects=[
        dict(name='Rajan', robe='#2e8b57', stmt=('did', 'Ashraf'), short='"Ashraf did it!"', mood='sus'),
        dict(name='Shalini', robe='#d6336c', stmt=('not', 'Shalini'), short='"I didn\'t do it."', mood='sus', stache=False, cap='bun'),
        dict(name='Ashraf', robe='#e08a1e', stmt=('honest', 'Rajan'), short='"Rajan tells the truth."', mood='sus'),
    ],
    beats=[
        dict(id='h1', scene='lineup', fail='99% FAIL', ml='മരവീട്ടിലെ കൊലയാളി ആരാണ്? തൊണ്ണൂറ്റൊമ്പത് ശതമാനം പേരും ഇത് തെറ്റിക്കും!',
             en='Who is the *KILLER* in the treehouse? *99%* get this wrong!'),
        dict(id='h2', scene='place', place='treehouse', ml='അതിരപ്പിള്ളി വെള്ളച്ചാട്ടത്തിനടുത്തുള്ള റിസോർട്ടിൽ, ഒരു സഞ്ചാരിയെ, രാത്രി മരവീട്ടിൽ മരിച്ച നിലയിൽ കണ്ടെത്തി.',
             en='A *tourist* was found *dead* in a *treehouse* near Athirappilly falls.'),
        dict(id='h3', scene='police', talking=True, ml='പോലീസ് മൂന്നു പേരെ ചോദ്യം ചെയ്തു.', en='Police questioned *three* people.'),
        dict(id='h4', scene='rule', ml='പോലീസിന് ഒരു കാര്യം മാത്രം ഉറപ്പാണ്.', en='Police are sure of just *one* thing...'),
        dict(id='h5', scene='rule', truth=True, truth_dt=0.5, lies=True, lies_dt=1.6,
             ml='ഇവരിൽ ഒരാൾ മാത്രമേ സത്യം പറയുന്നുള്ളൂ. ബാക്കി രണ്ടുപേരും കള്ളം പറയുന്നു.',
             en='Only *ONE* of them tells the *TRUTH.* The other two are *lying.*'),
        dict(id='h6', scene='solo', who=0, pose='point', mood='angry', bubble='ASHRAF DID IT!', bubble_col='#e8283c',
             ml='റിസോർട്ട് കെയർടേക്കർ രാജൻ പറഞ്ഞു, അഷ്റഫ് ആണ് കൊന്നത്.', en='Caretaker *Rajan* said: "*Ashraf* did it!"'),
        dict(id='h7', scene='solo', who=1, pose='chest', mood='sus', bubble="I DIDN'T DO IT!", bubble_col='#1a1a1a',
             ml='പക്ഷിനിരീക്ഷണ ഗൈഡ് ശാലിനി പറഞ്ഞു, ഞാൻ കൊന്നിട്ടില്ല.', en='Bird-watching guide *Shalini* said: "*I* didn\'t do it."'),
        dict(id='h8', scene='solo', who=2, pose='shrug', mood='sus', bubble='RAJAN IS HONEST!',
             ml='ജീപ്പ് ഡ്രൈവർ അഷ്റഫ് പറഞ്ഞു, രാജൻ പറയുന്നത് സത്യമാണ്.', en='Jeep driver *Ashraf* said: "*Rajan* tells the truth."'),
        dict(id='h9', scene='summary', pre=0.3, ml='ഒരാൾ മാത്രം സത്യം. ഒരാൾ മാത്രം കൊലയാളി. ആരാണത്?', en='Only one tells the *truth.* Who is the *killer?*'),
        dict(id='h10', scene='summary', typing=True, follow=True, type_dt=0.3,
             ml='ഉത്തരം കമന്റിൽ ടൈപ്പ് ചെയ്യൂ. ഉത്തരം അറിയാൻ ഫോളോ ചെയ്യൂ!',
             en='Type *ANSWER* in the comments! *Follow* for the answer!', post=1.5),
    ])

if __name__ == '__main__':
    tl, ans = build(CASE, '/home/claude/pz/out', 'KP_Athirappilly_Treehouse_Mystery_Mini', stills='stills' in sys.argv)
    print('TOTAL', round(tl.end, 1), 'ANSWER', ans)
