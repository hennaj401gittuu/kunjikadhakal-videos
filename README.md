# Kunjikadhakal mystery engine

Engine for the Kunjikadhakal mystery/riddle Shorts and long videos.

## Setup (cloud session)
1. Copy files: `pz/*` -> /home/claude/pz/, `ml/audio.py` -> /home/claude/ml/audio.py, `mltts.py` -> /home/claude/mltts.py
2. Malayalam TTS model (AI4Bharat): download https://github.com/AI4Bharat/Indic-TTS/releases/download/v1-checkpoints-release/ml.zip, unzip to /home/claude/tts/ (so /home/claude/tts/ml/fastpitch/best_model.pth exists); in ml/fastpitch/config.json set the speakers_file path to the absolute /home/claude/tts/ml/fastpitch/speakers.pth.
   pip install --break-system-packages torch torchaudio coqui-tts torchcodec pycairo soundfile scipy pillow
3. Fonts: copy Poppins-Bold.ttf / Poppins-ExtraBold.ttf (and Baloo Chettan 2) to ~/.fonts and run `fc-cache -f`.
4. Example: `python3 pz/case_houseboat.py stills` (contact-sheet stills) then `python3 pz/case_houseboat.py` (renders a 1080x1920 Short).

## wd.py
- `solve(names, stmts)` checks a whodunit has exactly ONE answer (statements: ('did',X), ('not',X), ('liar',X), ('honest',X)). `build()` asserts it.
- Scenes: lineup (99% FAIL), place (crime location card), police, rule (1 TRUTH / 2 LIES), solo (suspect in spotlight + bubble), summary (+ typing ANSWER box + Follow).
- Narrator: male, pitch 1.15, tempo 1.20 (matches the reference, ~155 Hz, fast, almost no pauses). All on-screen text English; narration Malayalam.
- Extend with new scene functions for logic riddles (countdown clock, eye-line arrows) and door/choice riddles (timer bar, reveal).

## long/ (16:9 whodunit marathon, added 24 Nov 2026)
- `long/longvid.py`: 1920x1080 scenes (teaser, case title card, 3-suspect line-up with bubbles, rule pill, 5 s pause clock, per-suspect truth table test, reveal + "+1 POINT", score/subscribe end). Copy long/* to /home/claude/long/.
- `long/cases.py`: case list (each verified with solve()); `fix.py` brute-forces unique statement sets.
- `python3 run.py stills` -> contact stills; `run.py audio` -> long.wav + meta.json (chapters, answers); `run.py video 0 2` and `run.py video 1 2` render halves in parallel, then concat + mux.
- wd.py `flat()` now has a 'tea' (Munnar tea estate) location.

## Logic riddle + Which Door (added 24 Nov 2026)
- `pz/riddle_bridge.py`: logic-riddle Short pattern (jail yard at sunset, striped prisoners with ball-and-chain, red LED countdown clock on a pole, paper signs, dashed orange arrows, thought bubbles, 5 s think clock, typing ANSWER + Follow). BFS check of the answer.
- `long/doors.py` (+ doors_data.py, doors_beats.py, dthumb.py): 16:9 "Which Door?" marathon — corridor with circled-number doors, orange trench-coat detective host, ~30 hazard rooms (`hazard(kind)`), red timer bar, 5 s pause clock, wrong-door X, reveal walk-in, reason card + "+1 POINT". `python3 doors.py stills|audio|video 0 2`.

## Money brain-teaser marathon + Kovalam case (added 24 Nov 2026, run C)
- `money/money.py` (+ stories.py, verify.py, thumb.py): 16:9 "Money Brain Teasers Marathon" in paper-cut style (peach sky, pale sun, paper clouds, teal hills, Kerala shop row with name boards, mundu/saree figures, ₹ notes passed hand to hand, price bubbles, paper signs, deep-blue caption band, 5→1 think clock, ruled answer card + red stamp, +1 POINT, halfway card, comment-box end + Subscribe). Copy money/* to /home/claude/money/. `python3 verify.py` checks every answer; `python3 money.py stills|audio|video 0 2`.
- Narration numbers must be spelled in Malayalam words (the TTS has no digits).
- wd.py: new `flat()` location 'beach' (Kovalam lighthouse + resort cottage) and suspect cap 'bun' (woman's hair bun with jasmine).

## Money-story Short (9:16, added 25 Nov 2026, Kandupidi run B)
- `money/money_short.py` (+ `ledger_thief.py`): 1080x1920 paper-cut money Short (two-shop street, Pappan/thief-in-cap/Leela, night scene, pen-mark note close-up, rice sack, flying notes, STOLEN NOTE stamp, 5→1 clock, comment box ANSWER, +Follow→Following). Deep storyteller voice ('male', 0.88, 1.27) ≈ 123 Hz median; plucked-string bed + coin/register sfx. Copy to /home/claude/money/ next to money.py; `python3 money_short.py stills|render`. For a new story, replace BEATS (pos/pay/pay2/bub/rice/sign/stampit keys).

## Story-riddle Short (9:16, added 25 Nov 2026, Kandupidi run C)
- `money/riddle_short.py`: lateral-thinking story riddle in flat vector style (sunset road with palms + bokeh, Thrissur bank interior + loan form with typed fields, value chips, sunburst shock zoom with sweat drop, red no-sign over LYING/FORGOT, count-up bubbles, night scene with glowing ?, 5→1 clock, brain mascot + comment box ANSWER + Follow→Following). Captions lower-middle (y 1200) with dark outline. Reuses money.py person/bubble/clock5 and money_short.py bulb/comment_box/follow_btn/build_mix. Storyteller voice ('male', 0.88, 1.27) ≈ 125 Hz. Copy next to money.py; `python3 riddle_short.py stills|render`. Replace BEATS for a new riddle.

## Debt-chain money Short (9:16, added 26 Nov 2026, Kandupidi run A)
- `money/debt_short.py` (+ `ledger_debt.py`): variant of money_short.py with 4 characters (Jose/Hamsa/Leela/Traveller), walk=(who, x_from, x_to) entrances/exits, and a `circle` scene (three paper-circle portraits with OWES/PAID arrows and a note travelling round the chain). Storyteller voice ('male', 0.88, 1.33) ≈ 123 Hz.

## Beard story-riddle Short (9:16, added 26 Nov 2026, Kandupidi run B)
- `money/beard_short.py`: riddle_short.py variant (Best Beard contest stage instead of bank, entry card, `beard()` overlay for M.person, 1-20 count bubbles, stacked chips). Riddle: 20+ shaves a day but a long uncut beard (ANSWER: barber). Storyteller voice ('male', 0.88, 1.27) ≈ 111-129 Hz. `python3 beard_short.py stills|render`.

## TRY IT Short (9:16, added 26 Nov 2026, Kandupidi run C)
- `tryit/tryit_short.py`: brain/body trick done along with the video (floating arm / Kohnstamm effect). Soft pseudo-3D kid (yellow T-shirt, jeans; `kid()` with arm angles, moods smile/effort/wow) in a cosy room with a centre doorway, two-line top captions (white + coloured, outlined Poppins ExtraBold), STEP badges, 30 s circular countdown (`countdown()`), x-ray scene with glowing brain + yellow signal line to the shoulder muscle, effect-name card, comment box / share / Follow end. Beats with `at` are pinned to the countdown start. Soft female voice ('female', 0.95, 1.08) ≈ 223-240 Hz; ambient pad + bell bed. Copy to /home/claude/tryit/; `python3 tryit_short.py stills|render`. Replace BEATS/scenes for a new trick.

## Ladder story-riddle Short (9:16, added 27 Nov 2026, Kandupidi run A)
- `money/ladder_short.py`: beard_short.py variant (church wall + 30 ft ladder, measure arrow, SLIP/THUD fall scene that never shows the fall height, SAFETY CHECK card, Dr. Mini with stethoscope). Riddle: painter falls off a 30-foot ladder, not a scratch (ANSWER: bottom step). Captions/CTA never name a channel. `python3 ladder_short.py stills|render`.

## Detective Arjun episodes (16:9 long, added 27 Nov 2026) — `detective/`
- `chars.py`: RECURRING CHARACTERS, always reuse so they look identical: `ARJUN` (olive-khaki trench coat, dark belt, brass buttons, brown flat cap, moustache, notebook) and `MEENU` (round black glasses, side ponytail + yellow clip, teal kurta, white dupatta, mustard sling bag, banana chips). `human(ctx, x, y, s, spec, pose, t)` draws shaded full-body characters with realistic proportions (feet at x,y; s=1 -> 6 ft man ~900 px). Pose: face ±1, expr (neutral/smile/shock/scared/smug/think/sad/angry/laugh), talk 0-1, arm modes (down, hip, point, chin, notebook, write, chips, eat, up, wave, cuffed, give, torch, mop, hold) via 2-bone IK, walk, tilt, look. Guest specs: RAVI, VELU, SHANTHA, FAIZAL, POLICE. `python3 chars.py` writes a character test sheet.
- `bgs.py`: cached 2x backgrounds: Kerala palace museum exterior at night, gallery (dark/lit), store room, line-up room with feet height chart, parking lot, card backgrounds.
- `script.py`: beats (sec, speaker, Malayalam line, shot list, timer/card/ans/markers). Voices: narrator ('male',1.05,1.0) ≈148 Hz, Arjun ('male',0.97,0.98), Meenu ('female',0.92,1.0) ≈230 Hz.
- `ep.py`: shot system (each listed shot split into ~2 s sub-shots with Ken Burns, camera clamped to the world), clue inserts (lock, footprint + 4 sole options, CCTV monitor with date, ladder cobweb, receipt with date circle, recap tiles, who-did-it line-up), overlays (section badge, yellow timer bar + PAUSE pill, green answer box, blue numbered markers), cross-dissolves between sections, mystery pizzicato bed + ticks/stings/alarm, -14 LUFS. `python3 ep.py stills|audio|video <i> <n>|final <n>`; `case_check.py` proves exactly one culprit; `thumb.py` makes the black-bar thumbnail.
- For a new episode: write a new script.py + case_check.py and add/replace scene branches in `shot()`; keep chars.py specs unchanged.

## Ring-finger TRY IT Short (9:16, added 27 Nov 2026, Kandupidi run B)
- `tryit/ring_short.py`: ring finger that won't lift (hand flat, middle finger folded under). Reuses tryit_short.py (room, kid, caption2, badge, tag, comment box, follow). New: wooden `table()` background, top-down pseudo-3D `hand()` (per-finger lift 0-1, middle `fold`, ring `tremble`, `glow`, `xray`), x-ray `tendons()` with pink juncturae-tendinum bridges + PULLED TIGHT arrow, 10 s `countdown()`, OWN MUSCLE / NO EXTRA MUSCLE labels, JUNCTURAE TENDINUM name card. Female voice ≈ 230 Hz. `python3 ring_short.py stills|render`.

## Theatre whodunit (9:16, added 27 Nov 2026, Kandupidi run C)
- `pz/case_theatre.py`: "ONLY 1 IS LYING" variant (`n_true=2`; rule beats take `truth_label`/`lies_label`, summary takes `rule_label`). New wd.py `flat()` location 'theatre' (Star Cinemas single-screen hall at night: marquee bulbs, NIGHT SHOW poster, ticket counter, red projection-room window). End card no longer names a channel ("Follow for more mysteries!"). ANSWER: Jithin.

## Two-noses TRY IT Short (9:16, added 28 Nov 2026, Kandupidi run A)
- `tryit/nose_short.py`: Aristotle's illusion (cross middle over index, eyes closed, rub the nose tip: feels like two noses). New front-view hand `vhand()` (fingers up, crossing 0-1, glowing OUTER sides), `hand_at_nose()`, face close-up `face()` (kid at 2.2x, ghost noses). tryit_short.kid() now takes `nose=True` and mood 'closed' (eyes shut). Reuses ring_short countdown/table. Female voice ≈ 235 Hz. `python3 nose_short.py stills|render`.

## Hard Malayalam Riddles long video (16:9, added 28 Nov 2026) — `riddles/`
- `rbgs.py`: cached 2x backgrounds: studio (Arjun's office, chalkboard), Palakkad coconut market, Kottayam church clock tower (evening), Alappuzha backwater, Ammini Bakery (Kozhikode), paddy fields + 2 parallel tracks with STATION A/B, Jose Jewellery (Thrissur) + card backgrounds.
- `rv.py`: renderer (same shot system as detective/ep.py: ~2 s sub-shots, Ken Burns, cross-dissolves, RIDDLE n/6 badge, big RIDDLE n intro, question card + yellow timer bar + PAUSE pill, green ANS box). Props: clock_face (with angle arc), boat, dog, hen, rice sack, laddoo jar, digital scale, train, parrot, gold coin, brass balance. Answer cards per riddle + 'why people get it wrong' red cards + score/subscribe end.
- `script.py`: beats for #1 (coconut profit 30; clock 3:15 = 7.5°; dog/hen/rice boat 7 trips; heavy laddoo jar = jar 4 via 1..5 laddoos; trains 150 km at 40/35 + parrot 60 = 120 km; 9 coins 1 lighter = 2 weighings). `verify.py` checks every answer (BFS/brute force).
- `chars.py` (detective/) gained bottom='mundu' (white kasavu mundu) and guest specs RAJU, KUTTAN, AMMINI, JOSE. ARJUN/MEENU unchanged.
- For #N: write a new script.py (6 riddles, ~8:00-8:30; keep speech ~420 s + 6×7 s timers), add any new scenes in rv.py `shot()`, update verify.py. `python3 rv.py stills|audio|video i n|final n`; `thumb.py` makes the black-bar thumbnail.
- Voice note: Malayalam TTS ~2.3 words/s; the first draft of #1 was 10:12 and had to be cut to 8:14 — write tight lines.

## Boat-race whodunit (9:16, added 28 Nov 2026, Kandupidi run B)
- `pz/case_boatrace.py`: 1 TRUTH case. New wd.py `flat()` location 'boatrace' (backwater at night, BOAT CLUB shed with red window, festoon flags, long chundan vallam with tall stern, upright paddles). ANSWER: Remya.

## Hat logic riddle (9:16, added 28 Nov 2026, Kandupidi run C)
- `pz/riddle_hats.py` (+ `hats_verify.py` brute-force check): 3 prisoners in a line facing a wall, 5 hats (3 white/2 black), "I don't know" x2 then "I KNOW!" (ANSWER: white, never shown). Reuses riddle_bridge.py art (sky, wall, led, prisoner, paper, dashed_arrow, thought). New: `hat()` top hat on a suspect() head (hidden '?' / W / B), `wall_slab()` vertical WALL, hat table, SEES 2/1/0 eye-line arrows, spotlight answer beats, LED 10:00 clock counting down through the whole Short, end card "Type ANSWER in the comments!" + Follow (no channel name). `python3 riddle_hats.py stills|render`.

## Temple-festival whodunit (9:16, added 29 Nov 2026, Kandupidi run A)
- `pz/case_pooram.py`: 1 TRUTH case. New wd.py `flat()` location 'pooram' (Kerala temple with tiered copper roofs, glowing lamp tower, caparisoned elephant with golden nettipattam + red umbrella, TEMPLE OFFICE with red window, festoon bulbs). ANSWER: Gopalan.

## Detective Arjun episode 2: Who Stole the Wedding Gold? (16:9 long, added 29 Nov 2026) — `detective2/`
- Run from /home/claude/det2 with episode-1 files in /home/claude/det (chars.py, bgs.py). `bgs2.py` registers new cached backgrounds into bgs.BUILDERS: 'thar' / 'thar_dark' (Thrissur tharavadu in rain, wedding pandal with serial bulbs, neighbours' lit houses), 'room' / 'room_dark' (bride's room: window showing neighbours, dressing table, bed), 'view' (night through the window), 'dining' (sadya hall, lights on), 'verandah'.
- `ep2.py` = generic episode engine (same shot system as ep.py, but self-contained): dynamic props almirah(open/shut), wall_clock(crooked, dust-free patch, key), powder spill + sock print, gold_chain, umbrella, police_jeep, rain overlay + rain/thunder audio. Cards: view (LIGHTS ON markers), MAIN SWITCH lever, WHO SAW THE KEY (ticks/X), sole options (bare/chappal/sock/leather), front-door shoes, camera-back LCD photo with timestamp + FAKE ALIBI stamp, recap, camera-bag gold.
- chars.py: new shoes 'socks_dark', 'socks_grey', 'barefoot'; spec flag camera=True (DSLR on neck strap); props 'tea', 'camera'; `bag` now optional on kurta; guest specs SARASWATHI, KUNJAMMA, SHIBU, ANU, BABU. ARJUN/MEENU unchanged.
- Voices: tempo raised ~7% vs ep 1 to fit 8:00-8:30 (N 147 Hz, A 139 Hz, M 225 Hz measured). First draft was 9:47 — trimmed to 8:17.
- Path gotcha: import script.py from det2 BEFORE det is on sys.path (bgs2 appends det, never inserts at 0).

## Light-switch logic riddle (9:16, added 29 Nov 2026, Kandupidi run B)
- `pz/riddle_switch.py` (+ `switch_verify.py` brute force: impossible by sight alone, needs the bulb's heat): 3 switches outside a closed windowless room, 1 old yellow bulb, enter once (ANSWER never shown: 1 on 10 min then off, 2 on; lit=2, warm=1, cold=3). New art: `bulb()` (on/off glow, '?'), `switch()` (toggle ON/OFF, numbered badge), `panel()`, `cell_outside()` (brick cell front with iron door + paper sign), `cell_inside()` (cutaway room with cot + closed door), `eye_no()` (NO WINDOW icon). LED clock counts down from 10:00 through the Short. `python3 riddle_switch.py stills|render`.

## Swap-trick money Short (9:16, added 29 Nov 2026, Kandupidi run C)
- `money/swap_short.py` (+ `ledger_swap.py`): money_short.py variant with goods instead of change: VASU BAKERY / MINI TEXTILES shop row, Vasu (striped shirt), customer in `shades()` dark glasses, Mini (saree). New `box()` props (cake ₹250 / halwa ₹500) with per-beat `items` specs ('shelf', holder key, or ('move', from, to, delay)), `walk` now a list (several characters can walk in/out in one beat), `paydelay`. End card says "Follow for more mysteries!" (no channel name). Voice ('male', 0.88, 1.27) measured 122.5 Hz. ANSWER: ₹250 (never shown).

## Two-guards logic riddle (9:16, added 30 Nov 2026, Kandupidi run A)
- `pz/riddle_guards.py` (+ `guards_verify.py` checks every world): two arched iron gates (FREEDOM / hungry LIONS with glowing eyes in the dark), two identical guards (one always truthful, one always lies), ONE question to ONE guard. New art: `gate()` (stone arch, sliding iron bars, inside 'free'/'lions'), `bricks()` prison wall with torches, `sign()` FREEDOM/LIONS paper signs with paw prints, `truth_tag()` ALWAYS TRUTH / ALWAYS LIES pills. ANSWER (never shown): ask either guard "Which gate would the OTHER guard say is freedom?" and take the other gate.

## Hard Malayalam Riddles #2 (16:9 long, added 30 Nov 2026) — `riddles2/`
- Run from /home/claude/riddles2 with riddles/ and detective/ copied to /home/claude. `rv2.py` is GENERATED: riddles/rv.py minus the #1 riddle functions + `rv2_new.py` (worlds, props, cards, shot table) — edit rv2_new.py and rebuild (see the assembler in this session's notes: drop a1..a6/a3_card/trip_state/draw_item/b_ans_t/shot from rv.py, insert rv2_new.py before the overlays section, point imports at script2). Beats can set `inbox=True` when the answer card draws its own green box.
- `rbgs2.py` registers 'well' (Wayanad tharavadu yard, laterite well with pulley) and 'wellcut' (30 ft cross-section, FT px/ft) into rbgs.BUILDERS.
- New props: chips `packet()`/`chip()`, `frog()`, steel measuring `can()` with oil window, `barrel()`, burning `wick()` (uneven, flames at lit ends), `matchbox()`, snake boat `chundan()`, `boat_grid()` (25 boats A1..E5 with eliminations).
- Riddles: ages (Babu 40, son 10), Meenu's chips half+1 x3 = 14, frog 30 ft well day 28, 5 L/3 L oil = 4 L in 6 steps, two wicks = 45 min, 25 boats/5 lanes top 3 = 7 races. `verify2.py` checks all.
- Voices: N ('male',1.05,1.09), A ('male',0.97,1.06), M ('female',0.92,1.06) — the 1.03 draft ran 9:00; at 1.09 plus 3 lines cut = 8:24.

## Coconut missing-₹10 money Short (9:16, added 30 Nov 2026, Kandupidi run B)
- `money/coconut_short.py` (+ `ledger_coconut.py`): swap_short.py variant for the A/K/C cast (Ammini in saree, Kuttan striped shirt + mundu, Customer in cap). New `coconut()` paper prop and `pile(x, y, n)` triangle pile with a number tag; per-beat `piles` = {key: (x, n)} or ('anim', x0, x1, n0, n1, delay, dur) for merging/selling piles; `walkdelay` per walker; speech bubbles now clamp to their own width. Shop row raised (top=540) so the boards stay visible above the heads. Voice ('male', 0.88, 1.35) measured 123 Hz; 59.9 s. ANSWER (never shown): nobody took the ₹10 – 5 for ₹20 only matches 2+3 for 10 packs, Ammini's last 10 coconuts sold at ₹4 instead of ₹5.

## Wrong-way story-riddle Short (9:16, added 30 Nov 2026, Kandupidi run C)
- `money/wrongway_short.py`: ladder_short.py variant (side-view Alappuzha Market Road street bg with shop row, white one-way road arrows, moving cars, NO ENTRY + ONE WAY signs, red bus with destination board, traffic-police cap/whistle/belt overlay `police_kit()`, red WRONG WAY dashed arrow tagged with a name chip, eye-line arrow, POLICE ACTION card, FRIEND/BRIBE/EMERGENCY no-signs). Riddle: bus driver goes the wrong way past a policeman, no fine (ANSWER: walking). `python3 wrongway_short.py stills [fake]|render` (`fake` = stills with estimated timings before the voice model is ready).

## Gold-chain lodge money Short (9:16, added 1 Dec 2026, Kandupidi run A)
- `money/chain_short.py` (+ `ledger_chain.py` brute force: minimum cuts so a 7-link chain pays 1 link/night for 7 nights with change = 1 cut at link 3 -> pieces 1,2,4). coconut_short.py variant: MOHAN LODGE / SAINU JEWELLERS row, Mohanan (striped) / Traveller (cap) / Sainaba (saree); new `link()`/`chain()` gold chain prop (numbered, `apart` spread with red cut marks), `scissors()`, `moon_icons()` night counter. Voice ('male', 0.88, 1.41) measured 124 Hz; 58.4 s. ANSWER (never shown): ₹100.

## Detective Arjun episode 3: Who Stole the School Trophy? (16:9 long, added 1 Dec 2026) — `detective3/`
- Run from /home/claude/det3 with detective/ in /home/claude/det. `ep3.py` = `cat ep3_head.py ep3_mid.py ep3_tail.py` (head/tail are ep2's generic shot system + audio; edit ep3_mid.py for worlds/cards/shot table and re-cat).
- `bgs3.py` registers 'school' (two-storey Kerala govt school at night: arched verandahs, lit music room, KALOLSAVAM CHAMPIONS banner, wet football ground with puddles + goalpost, lit SPORTS shed), 'office' / 'office_dark' (HM office: trophy cabinet CAB, window WIN, desk + HEADMASTER plate, notice board), 'shed' (sports shed: banners, paint tins, footballs, high-jump mat, open front to the rain), 'gate' (school gate + tea cart + street lamp), 'music' (music room, harmonium, kids). `trophy()` gold rolling trophy.
- ep3_mid props/cards: window_glass (broken pane), cabinet_front (trophy / empty dust ring), boot_sole (muddy studded print), glass split card (inside clean / outside shards) + 'where does glass fall' diagram, key-box card + WHO KNOWS THE CODE ticks, top-down school map card (ground / roofed corridor / 200 m gate line / 9:00 / route), clock cards (8:50-9:15 away arc, 9:00 crash heard), football-boot close-up vs DRY CEMENT, recap, football-bag trophy reveal.
- chars.py: new shoes 'boots_football' (studs, mud, grass) and 'chappal_mud'; spec flag whistle=True; guest specs THOMAS, KUNJAPPAN, LATHA, SAJEEV, VINOD, MAMMU. ARJUN/MEENU unchanged.
- Voices ~8% faster than ep 2 (N 1.15, A 1.13, M 1.14): first draft est 9:17, after tempo + 3 cut lines 8:23. CULPRIT: Sajeev.

## Fish story-riddle Short (9:16, added 1 Dec 2026, Kandupidi run B)
- `money/fish_short.py` (+ `fish_verify.py` brute force over father->son structures: 2 fathers + 2 sons with 3 people = only a grandfather-father-son chain): wrongway_short.py look with new `lake_bg()` (Kumarakom backwater sunset), `reeds()`, `canoe()` (rods only, people hidden so the count is never shown), `fish()` karimeen (raw/fried), `basket()`, `leaf_plate()` (banana leaf, rice, fried fish, steam), 1-2-3 catch counter. Voice ('male', 0.88, 1.27); 51.6 s. ANSWER (never shown): grandfather, father, son.

## Afterimage TRY IT Short (9:16, added 1 Dec 2026, Kandupidi run C)
- `tryit/afterimage_short.py`: black & white photo turns COLOUR (negative colour afterimage). `scene_rgb()` draws a flat Kerala backwater picture (blue sky, yellow sun, green palms/grass, red boat); `images()` makes 'nat', 'inv' (YCbCr chroma flipped x1.35, luminance compressed) and 'grey' (luma) versions; `picture()` with a fixation dot. 20 s stare (T.CD_LEN=20) with NO zoom/flash on 'stare'/'grey' beats, picture switches to grey exactly at the countdown end. New art: `phone()`, `eye()` (droopy tired lid), colour `cell()` with zzz, `swatch()` + `arrow()` opposite-colour cards, NEGATIVE AFTERIMAGE name card. Female voice ('female', 0.95, 1.08) measured 220-237 Hz; 71.9 s. `python3 afterimage_short.py stills|render`.

## Rain story-riddle Short (9:16, added 2 Dec 2026, Kandupidi run A)
- `money/rain_short.py`: fish_short.py look. Monsoon village road bg (`rain_bg()`), animated `rain()` streaks + puddle `splashes()`, `cloud_band()`, `silhouette()` (push_group mask), neck-down giant close-up trick (M.person at s=5.5, head above frame), wet `postbag()`, post-office interior. ANSWER: bald (never show the head). Storyteller voice ≈122 Hz.

## Hard Malayalam Riddles #3 (16:9, added 2 Dec 2026) — `riddles3/`
- `rv3.py` = rv2.py generic parts + new worlds/props: water-hyacinth `clump()` coverage layers on the river bg (cached per fraction), `tablet()`, `sock()`, `egg()`, `coop()`, `uruli()` payasam pot, `kid()` icons, taste table. `rbgs3.py` adds backgrounds 'room' (night bedroom + almirah drawer) and 'kitchen' (sadya shed, 8 hearths). `verify3.py` checks all answers. Narrator ('male',1.05,1.06) ≈150 Hz; 64 beats = 8:29.
- Poppins has no ➜ / ✓ glyphs: use '=' or words.

## VOICE FIX + Stroop TRY IT Short (2 Dec 2026, Kandupidi run B)
- `pz/pz.py voice()`: owner's 1 Dec voice rule. NARR = ('female', 1.0, 0.95) natural pitch + clarity chain (highpass 110, -5 dB @250, +4 dB @3200, +2 dB @6000, compressor, loudnorm -15). MALE = ('male', 1.0, 0.94), WOMAN = ('female', 1.06, 0.95). Legacy tuples with pitch < 1.0 or tempo > 1.05 are mapped to NARR/MALE automatically (cache key prefixed 'v2').
- `tryit/tryit_short.py build_mix()`: bed + sfx high-passed at 150 Hz, bed set 20 dB under the voice RMS and sidechain-ducked, writes .voice/.bed stems for checking, final -15 LUFS. Optional bed_fn.
- `tryit/stroop_short.py`: SAY THE COLOUR, NOT THE WORD (Stroop effect). Multi-countdown TL (cds list), two 8 s rounds of 8 colour words (round 2 incongruent ink) with a yellow pacing pointer, answer chips, brain "reading = automatic" + WORD vs COLOUR fight scenes, STROOP EFFECT card. ~60 s. `python3 stroop_short.py stills|render`.

## Which Door Short (9:16, added 2 Dec 2026, Kandupidi run C)
- `pz/door_tusker.py`: 4-door riddle hosted by Detective Arjun (detective/chars.py `human(ARJUN)`): fort corridor with 4 arched numbered doors + torches, full-frame rooms (`room_fire`, `room_crocs` with open-jaw `croc`, `room_cobras` with hooded `cobra` + eyes in the dark), side-view `elephant()` tusker (musth streak, tusks, raised trunk, leg shackle + `chain()`), `pillar()`, `hall_bg()`, `measure()` arrows, top-down `plan()` with reach circle / wall path / walking Arjun, red timer bar + 5 s clock, X / tick reveal, comment box + Follow end. Outlined top captions with *yellow* key words. `verify()` checks one safe door. ANSWER: door 4. Needs /home/claude/tryit + /home/claude/detective copied. `python3 door_tusker.py stills|render`.
- wd.py: narrator is now pz.NARR (clear female) and build_mix uses a light high-passed bed 20 dB under the voice (-15 LUFS), per the 1 Dec 2026 voice rule.

## Blind-spot TRY IT Short (9:16, added 3 Dec 2026, Kandupidi run A)
- `tryit/blindspot_short.py`: THIS RED DOT WILL DISAPPEAR (blind spot / optic disc). Cover LEFT eye, RIGHT eye on the + (x 170), red dot at x 910, move the phone slowly closer/farther (~15-30 cm); round 2 = black line with a gap at the dot position that looks whole (filling-in). Test card is perfectly still (no zoom/flash), 15 s countdown. New art: `card()` test card, `eye()` with closing lid, `palm_hand()`, `phone()` moving with distance arrow, `eyeball()` side cross-section (retina dots, optic disc, nerve, rays), brain fill-in panel, BLIND SPOT name card. Clear female voice; 73 s. `python3 blindspot_short.py stills|render`.

## Detective Arjun episode 4: Who Stole the Houseboat Cash Box? (16:9 long, added 3 Dec 2026) — `detective4/`
- Run from /home/claude/det4 with detective/ in /home/claude/det. `ep4.py` = `cat ep4_head.py ep4_mid.py ep4_tail.py`.
- `bgs4.py`: 'hb_ext' (Vembanad backwater, moon, lit kettuvallam houseboat `houseboat()` with thatched roof `thatch()`, lanterns, island jetty), 'hb_cabin' / 'hb_cabin_dark' (teak cabin, secret white wall PANEL, window view, bed, table, almirah), 'hb_deck' (front lounge, lanterns, frying counter, far jetty with lamp at FAR_JETTY), 'hb_kitchen', 'hb_jetty' (close jetty in perspective + houseboat stern).
- ep4_mid: cast specs CHACKO, SASI (spec 'hand' = black grease hands), SARAMMA, TONY, RAHUL, PRIYA; new hand props patched into chars.draw_prop ('fish' turmeric karimeen, 'rawfish', 'phone', 'ladle', 'rag', 'box', 'cash'); `cash_box()`, `rod()` with hook still in its packet, `bucket()` with ice + rising box, `police_boat()`, `fish_shape()`, `turmeric_mark()`, `hand_icon()`; cards: who-knew-the-panel, yellow mark vs banana chip, whose hands, rod/bait tin, lake fish vs turmeric fish, 3 timestamped phone photos rendered from the deck world (`photo_surf`) + zoom into the 10:15 background, recap, bucket reveal.
- ep4_tail: audio per the 1 Dec voice rule (no bass in the bed, bed + sfx high-passed 150 Hz, bed 21 dB under the voice RMS + ducked, writes .voice/.bed stems, -15 LUFS).
- chars.py: optional spec key 'hand' (hand colour, e.g. grease). ARJUN/MEENU unchanged.
- Voices: N ('female',1.0,0.93), men ('male',1.0,0.94), Meenu ('female',1.06,0.95), Saramma ('female',1.03,0.95). 72 beats = 8:20. CULPRIT: Tony.

## 3-door Which Door Short (9:16, added 3 Dec 2026, Kandupidi run B)
- `pz/door_vulture.py`: door_tusker.py variant with 3 doors (DX 200/540/880). New rooms: `room_hornets()` (paper `nest()`s + 150 animated `hornet()`s), `room_spikes(drop)` (descending spiked ceiling slab on chains, yellow down arrows), `room_vultures(spread, exit_glow)` (perched `vulture()`s on `branch()`es, bald heads, hooked beaks, spread wings, optional green EXIT door), DEAD ANIMALS / LIVING PEOPLE `card()`s. ANSWER: door 3 (vultures are scavengers). Clear female narrator; 54.9 s, -15 LUFS, bed 23 dB under the voice. `python3 door_vulture.py stills|render`.

## Fort Kochi whodunit (9:16, added 3 Dec 2026, Kandupidi run C)
- `pz/case_kochinets.py`: 1 TRUTH case where the killer's own statement is the only true one. New wd.py `flat()` location 'kochinets' (Fort Kochi at night: big Chinese fishing net `cnet()` on a cantilever boom with counterweight stones and a dipping net bowl, NET HUT with red window, old street lamp, FORT KOCHI sign). Timeline gap raised to 0.2 s (voice rule). ANSWER: Pradeep.

## Mosquito Which Door Short (9:16, added 4 Dec 2026, Kandupidi run A)
- `pz/door_mosquito.py`: imports door_vulture.py (corridor, frame, labels, cards, end card 'DOOR 3!', bed) and adds `room_flood(level)` (stone room, gushing wall pipes, locked door, rising wavy water), `scorpion()` + `room_scorpions()` (sandy floor, 18 animated scorpions with pincers + curled red-tipped tails), `mosquito(male=True)` (bushy feathery antennae = male) + `room_mosquitoes()` (white-tiled lab, tube lights, flowers in sugar-water vials, MOSQUITO LAB 100% MALE sign drawn above the swarm, EXIT door), MALE/FEMALE cards. ANSWER: door 3 (only female mosquitoes bite). Clear female narrator; 55.8 s, -15 LUFS, bed ~25 dB under the voice. `python3 door_mosquito.py stills|render`.

## Hard Malayalam Riddles #4 (16:9, added 4 Dec 2026) — `riddles4/`
- Copy riddles/, riddles2/, riddles3/ and riddles4/ to /home/claude/. `rv4.py` = rv3.py generic head + `mid4.py` (riddle-specific worlds/props/cards/shots) + rv3 tail with a NEW audio section per the 1 Dec voice rule (no-bass pizzicato/pad bed, everything high-passed 150 Hz, bed 21 dB under the voice RMS + ducked, .voice/.bed stems, -15 LUFS). To rebuild rv4.py from mid4.py see the assembly note in this README (head = rv3 lines 1-450, tail = rv3 lines 1015-end).
- `rbgs4.py`: backgrounds 'bridge' (Ashtamudi lake steel truss rail bridge, BR_X0..BR_X1 = 400 m), 'munnar' (tea hills, zigzag PATH to TEA FACTORY), 'quiz' (LUCKY BOX TV stage, spotlights, host/player podiums, BOX_X).
- mid4 props: `bell()` + `sound_rings()`, `wristwatch()`, `tin()` + `chip_icon()` (banana/jackfruit chips, wrong-label slash), `lbox()` quiz gift box (open/closed, EMPTY/coin), `hill_pt()` path walker; answer cards a1_4..a6_4; `WRONG` red cards via `wrong_lines()`.
- Riddles: bell 6 strikes/5 s -> 12 strikes = 11 s; slow watch (50 min per real hour, set 6 AM, shows 4 PM) = 6 PM; 200 m train 72 km/h over 400 m bridge = 30 s; 3 wrongly-labelled chip tins = pick from MIXED; 6 km up at 2 / down at 6 = 3 km/h; Monty Hall lucky box = SWITCH (2/3). `verify4.py` checks all. Voices N ('female',1.0,0.93), A/B/K ('male',1.0,0.94), M ('female',1.06,0.95), AM ('female',1.03,0.95). 64 beats = 8:23.

## Athirappilly treehouse whodunit (9:16, added 4 Dec 2026, Kandupidi run B)
- `pz/case_treehouse.py`: 1 TRUTH case (Rajan "Ashraf did it" / Shalini "I didn't" / Ashraf "Rajan is honest"). New wd.py `flat()` location 'treehouse' (Athirappilly at night: continuous waterfall curtain with flowing streaks + mist, jungle silhouettes, big tree with a treehouse on a railed platform, red window, rope ladder, hanging lanterns, fireflies, ATHIRAPPILLY / TREEHOUSE RESORT sign). Clear female narrator; 48.9 s, -15 LUFS, bed ~20 dB under the voice. ANSWER: Rajan.

## Umbrella-refund money Short (9:16, added 4 Dec 2026, Kandupidi run C)
- `money/refund_short.py` (+ `ledger_refund.py`): swap_short.py variant on the new audio rules — clear female narrator (pz.NARR), gap 0.2 s, no bass in the pluck bed (HP 150 Hz, bed 21 dB under the voice + sidechain duck, sfx HP 120 Hz), -15 LUFS; writes stem_voice/stem_bed wavs for the level check. New: open striped `box()` umbrella with ₹300 tag, `rain()` overlay (beat key rain=True), `enter=[k]` beat key makes a character walk in again from off-screen, green-cap `capx()`. ANSWER: ₹200. `python3 refund_short.py stills|audio|render`.

## Lighthouse whodunit (9:16, added 5 Dec 2026, Kandupidi run A)
- `pz/case_lighthouse.py`: "ONLY 1 IS LYING" case (`n_true=2`): Babu fisherman "Kumar did it" / Ancy tea-stall "Kumar didn't" / Kumar night guard "Ancy is lying". New wd.py `flat()` location 'lighthouse' (Thangassery, Kollam: red-white striped tower with sweeping beam, rocky headland + foam, KEEPER hut with red window, THANGASSERY / LIGHTHOUSE sign). Clear female narrator; 49 s, -15 LUFS. ANSWER: Kumar.

## Detective Arjun episode 5: Who Stole the Tea Estate Payroll? (16:9 long, added 5 Dec 2026) — `detective5/`
- Run from /home/claude/det5 with detective/ in /home/claude/det. `ep5.py` = `cat ep5_head.py ep5_mid.py ep5_tail.py`.
- `bgs5.py`: 'est_day' / 'est_night' / 'est_dark' (Munnar Silver Hill estate: layered tea hills with rows, mist, silver oaks, workers' line houses on the far hill lit/dark, colonial office with red tiled roof + verandah + TIGER kennel, gate cabin + barrier, road), 'off' / 'off_dark' (estate office: plank walls, wall MIRROR, tea-tin shelf, empty clock nail CLK, calendar, rainy window, filing cabinet, desk, generator bulb; SAFE drawn dynamically), 'gate' (gate cabin open front, register, kettle, umbrella, barrier), 'lines_out' / 'lines_out_dark' (close line houses), 'lines_in' (line house room; TV drawn dynamically), 'town' (MUNNAR MEDICALS shop at night), 'weigh' (tea weighing shed, spring scale, sacks).
- ep5_mid: cast GEORGE, MURUGAN (spec 'wool' = monkey cap, patched into chars.head), LAKSHMI (spec 'jasmine' = jasmine string behind the bun), BIJU, ROHAN; props `dog()` German-shepherd Tiger (stand/bark/lie), `chain()`, `jeep()` (olive / police), `safe()` steel almirah (closed/open/money), `wall_clock()` (mirror=True flips, cracked), `tv()` on/off, `basket()` tea basket with rising money, `money()`, `bill_paper()`, `jasmine()`, rain overlay, lightning `flash()`, `stamp()` time labels. Cards: pay day, dog strangers-vs-known, mirror clock (3:20 in the mirror = 8:40), 12:00 - 3:20 maths, jasmine close-up, medical bill + 40-min map, who-is-left, power-cut timeline vs 'TV 8 to 9', recap of 4 clues, basket reveal.
- ep5_tail: same audio as ep4 (no-bass D-minor pizzicato bed, 150 Hz HP, bed ~21 dB under voice + ducking, stems, -15 LUFS) + `bark()` and thunder/rain sfx (beat sfx='bark'/'thunder').
- Voices N ('female',1.0,0.93), men ('male',1.0,0.94), Meenu ('female',1.06,0.95), Lakshmi ('female',1.03,0.95). First draft est 8:39; 3 lines cut = 8:24 (71 beats). CULPRIT: Lakshmi.

## Exact-change money Short (9:16, added 5 Dec 2026, Kandupidi run B)
- `money/change_short.py` (+ `ledger_change.py`): refund_short.py variant (RAFEEQ FANCY / SHABNA BAKERY, torch prop `box()` with ₹150 tag on a display counter, TRICKED! stamp). Clear female narrator (NARR), bed ~24 dB under voice, -15 LUFS. ANSWER: ₹350 (never shown).

## Surgeon story-riddle Short (9:16, added 5 Dec 2026, Kandupidi run C)
- `money/surgeon_short.py` (+ `surgeon_verify.py`): rain_short.py look; new props scooter/helmet, night road with street lamps, CITY HOSPITAL + flashing ambulance, WARD 5 bed (lying figure), operation theatre (lamp, monitor, lit OT sign, table), gender-neutral `surgeon()` (scrubs, cap, mask, eyes only), arm `sling()`, `mini_card()`. Uses pz.NARR (clear female narrator) and change_short.build_mix (bed high-passed 150 Hz, ~21-25 dB under voice, -15 LUFS). ANSWER: surgeon is his mother. `python3 surgeon_short.py stills|render`.

## Malayalam on-screen text (from 5 Dec 2026) — `mltext.py` + `fonts/Manjari-Bold.ttf`
- ALL on-screen text (captions, labels, bubbles, signs, cards, thumbnails) is now in MALAYALAM. Never draw Malayalam with cairo's toy text API (select_font_face/show_text): it does not shape conjuncts. Use `mltext.draw(ctx, text, cx, cy, size, color, stroke, hi, max_w, max_lines, anchor)`: shapes with Pillow + libraqm, wraps at spaces, shrinks to fit `max_w`, `*words*` in the highlight colour, thick outline. `mltext.measure()` for layout.
- Font: Manjari Bold (traditional conjuncts). Do NOT use Baloo Chettan 2 (reformed-script forms look wrong). No emoji inside Malayalam text. Digits, ₹, ? and ! are fine.
- Keep `mltext.py` and `fonts/` together (copy both next to your scene code). `python3 mltext.py` writes a test image: check that ന്റ, ത്ത, ണ്ണ, ച്ച, ഷ്ട look joined.
- Existing modules still draw English with Poppins: when reusing them, replace their caption/label/bubble/card text calls with mltext.draw.

## mlpatch.py — Malayalam everywhere in old modules (added 6 Dec 2026, Kandupidi run A)
- `pz/mlpatch.py`: `import mlpatch` FIRST (before wd/money/rv*): replaces `wd.text` / `wd.text_w` with Manjari-shaped Malayalam (mltext), same baseline contract, optional `stroke=`/`sw=` outline, cached surfaces, skips zero-scale pop-in frames (cairo raises 'out of memory' on a singular matrix). Every module that does `from wd import text` after the import gets Malayalam-safe text. Copy `mltext.py` + `fonts/` next to it (in /home/claude/pz/).
- Manjari has NO '→' glyph (draws a box): use '–' or ':'. '×', '÷', '−', '•', '₹', '%' are fine. Follow/Subscribe button mock-ups stay English via cairo show_text (allowed).

## Two-phones money Short (9:16, added 6 Dec 2026, Kandupidi run A) — first Malayalam-text Short
- `money/phones_short.py` (+ `ledger_phones.py`): imports change_short.py for street/people/audio; new Malayalam shop boards (ഷിബു മൊബൈൽസ് / ലീല സ്റ്റോഴ്സ്), smartphone `phone()` prop with ₹1200 tag, `pct_tag()` (+20% ലാഭം / -20% നഷ്ടം), `ledger_card()`, Malayalam chunk-reveal outlined `caption()` (1-3 words per chunk, *yellow* key words, bottom band y 1320), Malayalam comment box typing 'ഉ' -> 'ഉത്ത' -> 'ഉത്തരം' (never splits a conjunct). ANSWER (never shown): loss ₹100. 54.6 s, bed ~25 dB under voice, -15 LUFS.

## Hard Malayalam Riddles #5 (16:9, added 6 Dec 2026) — `riddles5/`
- Copy riddles/, riddles2/, riddles3/, riddles4/, riddles5/ and detective/ to /home/claude/. `python3 build_rv5.py` assembles rv5.py = rv4 head (lines 1-449) + mid5.py + rv4 tail (946-end) with the overlays switched to Malayalam (badge 'കടങ്കഥ n/6', big 'കടങ്കഥ n', pause pill 'വീഡിയോ പോസ് ചെയ്ത് ആലോചിക്കൂ'). Edit mid5.py, never rv5.py.
- mid5 overrides `ftext` (outlined Malayalam, auto-shrink to maxw), studio/title/score/sub cards in Malayalam, `q_overlay`, `WRONG` cards ('എന്തുകൊണ്ട് പലരും തെറ്റിക്കുന്നു?'). New props: `jackfruit()` (whole / cut halves), kitchen `weight()`, `pan_scale()` brass balance with items, `uruli()`, coconut `log_()` with 1 m cut marks, `saw()` + sawdust, `duck()` / `goat()` (lift=True raises 2 legs), `book()` / `shelf()` (Ramayanam 3 volumes), `door()` (open/closed, numbered), `corridor_world()`, 10x10 `grid()` + `door_state()` toggling. Worlds: kitchen (sadya shed), river log bank, well yard, church festival with 10 friends (FRIENDS specs), Babu's room shelf.
- Riddles: jackfruit 4 kg + half = 8 kg; 10 m log, 3 min per cut = 27 min; 30 heads 80 legs = 10 goats 20 ducks; 10 friends handshakes = 45; bookworm vol 1 page 1 to vol 3 last page = 6 cm; 100 doors toggled = 10 open (squares). `verify5.py` checks all. Voices N ('female',1.0,0.93), men ('male',1.0,0.94), Meenu ('female',1.06,0.95), Ammini/Kunjamma ('female',1.03,0.95). 62 beats, timers 6 s (last 7 s) = 8:21. `thumb5.py` = black bar 'കടുകട്ടി കടങ്കഥകൾ #5' + 100-doors corridor.

## Lift story-riddle Short (9:16, added 6 Dec 2026, Kandupidi run B)
- `money/lift_short.py` (+ `lift_verify.py`): surgeon_short.py structure with Malayalam text (mlpatch + phones_short.caption at y 1250 over a soft dark band). New: `building()` 10-floor flat (morn/eve/rain modes, floor numbers, highlighted floors, glass lift shaft with moving car), `display()` lift floor indicator, schoolboy `kid()` with bag and closed dripping umbrella, `stairs()` with 8/9/10 landings, `lobby()` closed lift doors (buttons never shown), security guard with cap. ANSWER (never shown): too short to reach button 10, presses it with his umbrella on rainy days. Clear female narrator; 55.7 s, -15 LUFS, bed ~24 dB under voice.

## Motion-aftereffect TRY IT Short (9:16, added 6 Dec 2026, Kandupidi run C)
- `tryit/mae_short.py`: THIS PICTURE WILL SHRINK (motion aftereffect / waterfall illusion). Stare 20 s at the red dot of a numpy log spiral `spiral_surf()` whose stripes flow OUTWARD (~1.1 Hz per point, smooth, no flashing), then a perfectly still backwater picture (afterimage_short `picture('nat')`) and your hand seem to shrink. All text Malayalam: imports mlpatch first, overrides `T.otext`, own `cap2()` chunk captions (2 words/chunk, white + coloured line), `tag()` 1.3x for Manjari, Malayalam comment box with conjunct-safe typing stages. New art: outward/inward `flow_icon()`, motion-cell groups (outward tired / inward win), waterfall scene with water-down / rocks-up arrows, name card with small English sub-line. Clear female narrator; 74.9 s, voice 25 dB over bed, -15 LUFS. Note: guard pop-in countdowns (`a > 0.12`) — tiny scale -> font size 0 crash in mltext.

## Lorry story-riddle Short (9:16, added 7 Dec 2026, Kandupidi run A)
- `money/lorry_short.py` (+ `lorry_verify.py`): lift_short.py structure, all text Malayalam. New `ghat_bg()` (Thamarassery ghat: overcast neutral sky with no sun/moon, layered hills, hairpin road, yellow-black guard rail, road + verge), `ghat_sign()`, black Kerala goods `lorry()` (side view, lights on/off, driver in window, spinning wheels), unlit `lamp_post()`, `moon_icon()`, `leela()` woman in black saree, dashed orange `eyeline()`. ANSWER (never shown): it was daytime. Clear female narrator; 52.6 s, -15 LUFS, bed ~24 dB under voice.

## Detective Arjun episode 6: Who Stole the Christmas Cash? (16:9 long, added 7 Dec 2026) — `detective6/`
- Run from /home/claude/det6 with detective/ in /home/claude/det and pz/ (mlpatch, mltext, fonts) in /home/claude/pz. `ep6.py` = `cat ep6_head.py ep6_mid.py ep6_tail.py`. FIRST Malayalam-text detective episode: head imports `mlpatch` before everything; badge/pause/answer/card overlays in Malayalam; `ftext()` shrinks Malayalam labels to a max width.
- `bgs6.py`: Joy Bakery, Thrissur, Christmas week — 'ext_eve'/'ext_night'/'ext_rain' (bakery with tiled roof, Malayalam name board, fairy lights, glass display or rolling shutter, side lane, Varghese's star-lantern shop with glowing paper stars, town + church tower), 'bak'/'bak_dark' (back door, flour-sack rack, half-hidden main switchboard, bread shelves, glass counter with plum cakes, mini tree, big steel oven with live display panel, office door, CCTV), 'off6' (office: open steel cupboard, calendar, rainy window), 'church' (carol practice hall), 'road6' (rainy town road, Ollur sign), 'bus6' (Bakery Junction bus stop + private bus). Reusable `star()` Kerala paper star lantern, `fairy()` lights, `plum_cake()`.
- ep6_mid: cast JOY (blue shirt + mundu), SHAJI (baker, `chef=True` -> chef cap patched into chars.head), RESHMA (purple kurta), NITHIN (red delivery shirt), VARGHESE (green shirt + mundu). Props: `cashbox()`, `umbrella()` dripping, drip `TRAIL`/`drops()`, `oven_panel()` (run/stop 35:00/off), `phone_app()` delivery list, `ticket()` bus ticket (24-hour time), `scooter()` with cake boxes, `flour_bin()` with floury cash, `key_icon()`. Cards: title, cash, 4 key-holders, oven maths, top-down drip-trail plan, out-two/out cards, app, map (9 km), ticket 24-hour explain + story-vs-ticket timeline, recap (4 tiles), flour reveal, end card.
- Case: oven 60-min timer from 9:00 stopped at 35:00 = 9:25; wet drips (rain from 9:15) straight from the back door to the hidden switch + key = insider; Nithin delivering in Ollur 9 km away at 9:25; Reshma's 'took the 8:50 bus' vs ticket 21:40 = 9:40 PM. CULPRIT: Reshma (cash hidden in the flour bin). `case_check.py` proves it.
- Voices N ('female',1.0,0.93), men ('male',1.0,0.94), Meenu ('female',1.06,0.95), Reshma ('female',1.03,0.95). 68 beats = 8:18. `thumb6.py` = black bar 'ആരാണ് ക്രിസ്മസ് പണം മോഷ്ടിച്ചത്?' (mltext, max_w 1200) + bakery scene.

## Foot-and-6 TRY IT Short (9:16, added 7 Dec 2026, Kandupidi run B)
- `tryit/foot_short.py`: YOUR FOOT WON'T OBEY YOU (hand-foot coupling): seated, right foot circles clockwise, right hand writes 6 in the air, the foot flips. Imports mae_short (cap2, otext, tag, comment box). New: `seated_kid()` (kid on a wooden chair, front-view seated legs, circling foot cw/ccw), 2-bone IK drawing arm (patches `T.arm` via HAND targets), `six_pt()` 6 path + animated `six_card()`, `clock_card()`, `circ_arrow()`, brain-to-hand/foot crossing signals, coupling card. 10 s countdown (foot flips at +6 s). mltext needs `fonts/` next to mltext.py (copy fonts/ into tryit/ and pz/). 73 s, voice ~25 dB over bed, -15 LUFS.

## Kathakali whodunit (9:16, added 7 Dec 2026, Kandupidi run C) — first Malayalam-text whodunit
- `pz/case_kathakali.py`: imports `mlpatch` first and monkey-patches wd for Malayalam: chunked outlined top `caption()` (1-3 words, *yellow*), Malayalam crime `tape()`, `lineup()` with the 99% pill above the suspects (bottom 420 px clear), bigger `rule()`/`avatar()` names + pills, `bubble()` via mltext (shrinks, max 2 lines), `summary()` with Malayalam statement cards, conjunct-safe comment-box typing (ഉ/ഉത്ത/ഉത്തരം), English '+ Follow' mock-up and Malayalam CTA. New location 'kathakali' (Cheruthuruthy koothambalam at night: tiered roofs, `lamp()` kalivilakku, thirasheela curtain, chenda, അണിയറ hut with red window, ചെറുതുരുത്തി sign). Suspects use English `key` for solve(); display names are Malayalam. Reuse this file as the template for new Malayalam whodunits. ANSWER: Radhika. 48.2 s, -15 LUFS, voice ~25 dB over bed.
- wd.py stills now take 2 frames per scene beat (~19 stills) for the contact sheet.
