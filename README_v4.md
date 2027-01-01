# Midnight Witness v4 — "Weird History" doodle format (from 6 Dec 2026)

Modelled on the owner's two reference Shorts from the channel "Historical Doodle" (Cleopatra's crocodile-dung
contraception; Byzantine princess Theophano mocked for her daily baths and her tiny golden fork). README_v3.md still
applies for research/accuracy, never-repeat, safety rules, uploading and posting, except where this file says otherwise.
Stick figures (stickscene.py) and render_short.py / render_seg.py are RETIRED for new videos: use doodle.py + render_doodle.py.

## 1. Genre
Weird, shocking, funny TRUE history about how people really lived: hygiene, beauty, medicine, food, sex-free romance
and marriage customs, jobs, taxes, toilets, royal habits, strange laws, inventions of everyday things, famous people's odd
habits. Always a famous name or a famous civilisation (Cleopatra, Roman emperors, Vikings, medieval monks, Versailles,
Victorian London, Byzantine princesses, Tudor kings...). The twist is "they did WHAT?" plus a funny or ironic ending.
Keep it family-friendly: no sexual detail, no gore, nothing mocking ethnic or religious groups (laugh at the practice,
not at a people), no recent tragedies. Every fact from a source read in the run; legends marked "legend says".

## 2. Script style (copy the reference)
- Story told in quick past-tense sentences, like telling a friend a crazy fact. Short sentences, concrete objects.
- Sentence 1 = the shocking claim in under 15 words ("In ancient Rome, the most valuable liquid wasn't wine.").
  Sentence 2 = the punch ("It was urine."). No greeting, no "did you know", no channel name.
- Then: who / how it worked / the most disgusting or surprising detail / a famous person's reaction / the ironic
  ending or modern link ("That's why we still say money doesn't stink.").
- Short: 130-165 words, 11-15 segments (one sentence each), 50-62 s. Long video: 1,500-2,100 words, 140-190 segments,
  either one big story or "N strange things <civilisation> did" with 5-8 parts, each with its own mini-hook.
- Script settings: MODE = "short" | "long", MOOD = "curious" (or "dark"), SPEED = 1.0, GAP = 0.2, PITCH = 0.96, EMPH = [key words].

## 3. THE GOLDEN RULE: draw exactly what the sentence says
The owner rejected a version where the pictures only showed people standing. EVERY segment must show the object,
action or reaction the sentence mentions:
- an object is mentioned -> it is on screen, big (an "insert" close-up or a thing in the scene);
- an action is mentioned -> a person does it (pose / action / held item: stomping, sniffing, pinching nose, brushing...);
- a reaction -> the face shows it (disgust, shock, laugh...) and the camera can shake;
- a number or money -> coins, a tablet or a sign; smell -> stink lines; clean/shiny -> sparkle.
Before rendering, go through the list sentence by sentence and check this. Max 3 people per scene; the main person
always big. Use "insert" close-ups for 2-4 key objects per Short.

## 4. Scene DSL (render_doodle.py)
seg("doodle", text, bg=..., shot="wide"|"medium"|"close", people=[...], things=[...], focus=[x,y], zoom="in"|"out", fx=...)
seg("insert", text, bg=..., obj={kind, s, y, stink, sparkle, spin, bob, label}, fx=...)   # one object filling the frame, background blurred
seg("card", text, title=..., small=...)                                                     # long videos only: chapter card

people item: {"look": LOOK, "x": 0-1, "emo": EMO, "pose": POSE, "held": THING, "action": ACTION, "facing": 1|-1,
              "s": size mult, "y": feet (0-1 of H), "stink": True, "sparkle_teeth": True, "sweat": True}
              or build a look inline: outfit, cloth, cloth2, skin, hair, haircol, head, headcloth, beard, jewel, makeup, female, body.
things item:  {"kind", "x", "y" (base, 0-1 of H), "s", "front": True (drawn over people), "stink", "sparkle", "spin", "bob", "label" (sign text)}

- LOOKS: cleopatra, egypt_woman, egypt_servant, egypt_old_woman, egypt_man, egypt_priest, pharaoh, emperor, roman_young,
  roman_senator, roman_general, roman_woman, roman_worker, poet, queen, princess, king, noble_man, peasant_man,
  peasant_woman, maid, monk, nun, bishop, doctor, lady_1700s, gentleman_1700s, victorian_man, victorian_woman, merchant, child.
- outfits: egypt_dress, egypt_kilt, toga, gown, royal_robe, robe, monk, nun, kaftan, tunic, peasant, soldier, victorian.
  hair: egypt_bob, bob, long, long_wavy, braids, bun, short, short_curly, receding, tonsure, bald.
  head: egypt_band, headband, crown, tiara, veil, headscarf, wimple, cap, laurel, helmet, turban, tophat, wig_white.
  skin: light, fair, tan, olive, brown, dark. jewel: collar, pearls, cross. makeup: kohl.
- EMO: neutral, happy, bliss, smug, smirk, laugh, grin, shock, scared, disgust, sad, cry, worried, angry, proud.
- POSE: stand, point, wave, cheer, hips, shock, hold, hold2, think, shrug, pray, cover_mouth, reach, stir, pinch_nose,
  sniff, offer, brush, write, facepalm, both_out, carry.  ACTION: stomp, jump, walk, shake (head).
- THINGS: pot_urine, vat, toga_pile, toga_clean, amphora, jar, bowl, scroll, scroll_open, quill, book, lamp, candle,
  goblet, fork, crown, coins, big_coin, tax_tablet, sign (label=text), plate, bread, herbs, potion, dung, cat, chest,
  bathtub, bed, table, throne, twig_brush, smoke, steam.
- BACKGROUNDS: egypt_palace, egypt_house, egypt_bedroom, nile, temple, roman_street, fullery, bathhouse, throne_room,
  castle_hall, banquet, church/byzantine, street/medieval_street, market, bedroom, apothecary/kitchen/workshop,
  balcony/night, field/village/battlefield, plain.
- fx: smoke, steam, sparkle, rays, shake (camera shake on a shock line), dark, flash.
- If a story needs an object or setting that does not exist yet, ADD it to doodle.py (thing() or background()) in the
  same flat-colour + thick-outline style, test-render it, and push it to mw-engine with the run.

## 5. Look (matches the reference)
Vertical 1080x1920 Shorts (long videos 1920x1080). Full-colour cartoon, thick dark outlines, warm lamp-lit grade,
slow camera push-in (or pull-out) on every shot, quick cuts every 3-5 s with a soft whoosh, ONE big word on screen at a
time (Bebas Neue, white with black outline, centre at 2/3 height; numbers and EMPH words in yellow), faint
"Midnight Witness" mark top-right, light storybook music under the voice. No hook title box.

## 6. Build
Short:  python3 ENG/tts_all.py ; python3 ENG/render_doodle.py one 0 (and 2-3 more; LOOK at frames) ;
        nohup python3 ENG/render_doodle.py work 0 2 & nohup python3 ENG/render_doodle.py work 1 2 & (wait for WORKER DONE) ;
        python3 ENG/render_doodle.py final  -> short.mp4.  Cover: a frame of the most striking scene (ffmpeg -ss T) as cover.jpg.
Long:   same with MODE = "long" -> video.mp4 (two-pass encode if over 95 MB). Thumbnail: a bright doodle scene of the
        main person with the key object + 2-4 huge words (see section 7).
Example: example_doodle_short.py (Roman urine tax, approved by the owner on 5 Dec 2026).

## 7. Titles, thumbnails, captions
- Short titles: curiosity + emoji + #Shorts, e.g. "Rome Taxed Pee. Here's Why 🏺 #Shorts", "Cleopatra's Disgusting Birth Control 🐊 #Shorts".
- Long titles: "Disgusting Things <Civilisation> Did Every Day", "The Weirdest Habits of <Famous Person>", "What Life Was REALLY Like in <Place/Era>".
- Long thumbnail: render a single 1280x720 doodle frame (render_doodle scene drawn at landscape) with the main person
  reacting (disgust/shock) next to the key object, plus 2-4 huge yellow/white words (e.g. "THEY DRANK THIS?").

## Added 16 Dec 2026 (Roman emperors)
- Looks: augustus, augustus_wrapped, tiberius, domitian, nero, nero_red, commodus (lion skin), commodus_gold, cassius_dio, suetonius, senator_2, senator_3, elagabalus, praetorian, praetorian_2, julianus, sulpicianus, honorius, poultry_keeper, alaric, diocletian, diocletian_gardener, maximian, procopius, modern_woman.
- Settings: arena, black_room, roman_palace, roman_banquet, vault, storm, praetorian_camp, split_garden, split_today.
- Things: ostrich, ostrich_head, laurel_sprig, club, wooden_sword, lead_plate, lyre, seal, sealskin, lightning, sandal_left/right, cucumber, cucumber_cart, stylus (label "fly"), name_slab (label), black_feast, ghost_dancer, air_cushion (label "flat"), lion, leopard, lion_skin, spider_web, spoon (label), wax_food, rooster, calendar, elephant, camel, snow_mountain, petals, crowd (label bored/shock/angry), chariot (label "broken"), ten_horses, gladiator_helmet, pouch (label), rome_city (label "fire"), sleeper (label "nero"), bier, bee, titled_book (label "A|B"), crossed_list, hand_five, dice, purple_cloak, baby.
- thumb.json accepts "fs" (word size, 0.17 default) and "gap" (line spacing, 0.2 default).

## Added 16 Dec 2026 Shorts (Buckland, Edo night soil, Xerxes and the sea)
- Looks: buckland, archbishop_harcourt, regency_lady, regency_man, edo_farmer, edo_farmer_2, edo_landlord, edo_woman, daimyo, persian_soldier, persian_soldier_2.
- Settings: hellespont, hellespont_storm, edo_street, edo_farm, modern_bathroom.
- Things: dining_table (front, y 0.93), royal_heart, heart_box, heart_box_empty, mice_toast, mole_plate, fly_plate, hedgehog_plate, roast_ostrich, crocodile_steak, hyena (label = name tag), dino_skeleton, animal_parade, walnut, koban, koban_pile, yoke_buckets, daikon, daikon_pile, edo_toilet, pee_pot, sake_barrel (label), modern_toilet, crop_rows (label "green"), long_scoop, whip (held), whip_big (insert), shackles, branding_iron, sea_face (label scared/smug/angry; y 0.85+ so captions miss the face), boat_bridge (label "broken"), water_splash (use this for water: "splash" is red wine and looks like blood), gold_bowl, sea_gifts.
- To show someone holding a small object up: pose "wave" + held + facing 1 (the "offer" hand falls below the captions in close shots).
- thumb.json vertical covers: "fs" 0.15, "vgap" 0.115, "top" 0.14 give huge words (words now fill up to 90% of the width).

## Added 17 Dec 2026 (pirates)
- Looks: blackbeard, blackbeard_fuses, pirate_red, pirate_blue, pirate_green, pirate_dark, pirate_patch, pirate_hatless, pirate_hatless_2, pirate_hat, hornigold, hornigold_hat, passenger, passenger_hat, roberts, bonnet, bonnet_gown, bonnet_wife, colonial_child, henry_morgan, ship_surgeon, pirate_judge, captain_kidd, colonial_governor, navy_officer, newton_actor, stevenson. Heads: cocked_hat (looks better than "tricorne"), tricorne_feather, tricorne_wig, bandana, bandana_spots, bandana_patch, judge_cap.
- Settings: ship_deck, ship_deck_night, ship_bow, ship_hold, ship_hold_smoke, captain_cabin, island, jungle, charleston (colonial port), pirate_sea, pirate_storm, film_set.
- Things: speech (bubble, label "LINE|LINE"), price_list (label "#HEADING|ITEM=PRICE|..."; good for any rules/price list), journal_page (label), silver_coins (label), tally, pirate_ship, small_ship, jolly_roger, cocked_hat, hats_pile, hats_floating, wool_hat, rum_barrel (label), rum_empty, ribbon_beard, fuse, brimstone_pot, hardtack, weevil_biscuit, sea_turtle, leather_bag, leather_meal, salmagundi, seat_of_ease, lead_pipe, tow_rag, medicine_chest, clyster, treasure_map, shovel, plank, parrot, branch, judge_tree, leaf_clump, crowbar, flintlock, film_camera, paper_scraps, hammock, snuffed_candle, ballot, timber_furs, bookshelf, devil_shadow, chest_empty, wooden_leg.
- Do not reuse "calendar", "crossed_list" (Roman text inside) or "name_slab" (looks like a gravestone) for other eras: use tally, price_list or sign.

## Added 17 Dec 2026 Shorts (glass king Charles VI, Tyrian purple, Pepys' Parmesan)
- New props and settings now go in the EXTRA_THINGS / EXTRA_BGS dictionaries at the end of doodle.py (one small function each).
- Looks: glass_king, glass_man, glass_lady, charles_vi, charles_vi_nocrown, charles_vi_child, charles_vi_old, isabeau, pius_ii (any pope), purple_lady, purple_lady_plain, purple_senator, dye_worker, pepys, pepys_nightgown, admiral_penn, batten, baker_1666, henry_viii_plain. Head: nightcap.
- Settings: london_fire, london_1666, london_ruins, pepys_garden (night, fire behind), pepys_bedroom (1600s bedroom, fire in the window).
- Things: glass_goblet, glass_cracks (front, over a person), iron_robe, blanket_wrap (front, over a person on a throne: y 0.935, s 1.75), pillow, pillow_tied, paddle (held), stool, murex, murex_held, snail_pile, dye_gram, snail_trap, purple_vat, dog_purple, purple_dress, dye_scales, parmesan, parmesan_stack, pit (label wine/cheese/both/empty; front, y 0.92-0.95, s 1.5), buried_cheese, cart_side (front; rider y 0.85, s 0.85), pigeon, house_1666 (label "ruin"), bakery.
- "shovel" has its base at the blade tip, so do not use it as "held": place it as a front thing. The "theatre" setting has black gaps at the sides of the stage: use roman_palace or greek_theatre.

## Added 18 Dec 2026 (Henry VIII's court, Tudor England)
- Looks: henry_young (no beard), henry_beard, henry_big, henry_night, henry_muddy, henry_outlaw, henry_sport, outlaw, katherine, anne_boleyn, tudor_lady, louise_savoy, francis_i, wolsey (any cardinal), thomas_boleyn, tudor_courtier, tudor_courtier_2, tudor_courtier_3, yeoman, yeoman_2, tudor_cook, scullion, scullion_2, partridge, moody, butts (Tudor doctor), gong_scourer, will_sleepy (man in nightshirt), nelson.
- Heads (EXTRA_HEADS): tudor_cap, plain_cap, gable_hood, french_hood, outlaw_hood (headcloth colour), cardinal_hat, wet_mud.
- Settings: hampton_court (red-brick palace), tudor_hall, tudor_bedroom, tudor_gallery, tudor_kitchen (fires and spits), tudor_garden (wall with red crosses), cloth_of_gold (tents), ditch_field (muddy ditch).
- Things: tudor_bed (label straw/feather/stab/sit; "sit" = front thing at x of the person, y 0.95, s 1.5, person y 1.16, so someone sits in bed), dagger, red_cross_wall (label plain), easement, waste_chamber, scrub_bucket, cockentrice (label raw), spit_roast, wine_fountain (label BEER), gold_monkey, dragon_kite, broken_pole, legs_in_mud, mud_front (hides feet), legs_flat (king flat on his back), hawk, unicorn_horn, narwhal, ointment (label), coral_pearls, worms, football_boots, church_bell, bell_tower (label gone), black_tomb (label = name or "dust"), dream_tomb, floor_slab (label lines), gold_fork, sugar_castle, egg_mountain, log_pile, tapestry_hand, red_beard, love_letter, pill_box (label), brick_tower (Henry inside), gold_collar, outlaw_kit (bow).
- Big insert things need a smaller s (tudor_bed 1.4, easement 1.25, dream_tomb 1.35, bell_tower 1.2, brick_tower 1.5). To check a whole script quickly, draw one still per segment into a contact sheet: `python3 preview_sheet.py 0 44` in the run folder writes sheet_0.png (white bar = caption area).

## Added 18 Dec 2026 Shorts (London smoke kits, Yongle's giraffe, Sweden's bun king)
- `python3 preview_short.py` in a run folder writes sheet.png, one still per segment of a vertical Short (white band = captions). Use it before rendering.
- Looks: georgian_doctor, hawes, cogan, hunter, husband_1746, sailor_1746, lifeguard, yongle, jianwen, zheng_he, ming_scholar, ming_painter, malindi_envoy, japan_kid, adolf_frederick, oxenstierna, servant_1771, baker_se. Head: wig_crown.
- Settings: thames_1700s (St Paul's, jetty), zoo, stockholm_bakery.
- Things: patient (label out/smoke/warm/wife/wife_awake; front, y 0.95, s 1.75), clay_pipe (held), broken_pipe, smoke_bellows, rescue_kit, kiss_sign, nicotine, life_ring, giraffe (520 tall; label "scales"; keep x >= 0.4), giraffe_ship, giraffe_scroll, qilin (label dream/labels), zebra, ink_brush (held), semla (label suspect/milk/scared/happy), semla_held, semla_pile, semla_tower (14 buns), semla_exile, lobster_plate, kraut_bowl, kippers, champagne (held), king_bed, tally14.
- Hard names: spell them phonetically in script.py for the voice (cheelin, Yong-luh, Jung Huh), then after tts_all.py fix the caption spelling with sed in vo/*.json.
- About 145 words is the limit for 62 s; years and long names are slow to say.

## Added 19 Dec 2026 (The Weirdest Habits of Napoleon)
- Looks: napoleon_bath (white shirt), napoleon_old (St Helena, green coat), josephine, constant (valet), bourrienne, jl_david (painter), tsar_alexander, french_soldier (now 1800s coat, no Roman skirt), betsy, french_cook, mountain_guide, scientist_1980, auctioneer, shirley.
- Settings: tuileries (blue Empire room with gold stars), alps (snowy pass, falling snow), neman (wide river between two banks), longwood (damp green-wallpaper room), auction (modern red saleroom).
- Things: cologne_vial (label), boot_vial, pug (label angry/bite), kangaroo, black_swan, mule, painting (label horse = David's rearing horse, mule = the real crossing), raft_house, chessboard (label flip), cards (label cheat), snuff_box, licorice, gavel, bicorne_hat (label price), hat_boxes (label), ghost_sheet, wallpaper (label mold), radio, green_mist, french_flag. The old "flag" thing is the US flag: use french_flag for France.
- Captions now keep decimal points in numbers (1.9 no longer shows as 19).
- Someone "riding" a mule/horse does not work well (they stand on top): show the animal with the person walking beside it, or use painting "mule".

## Added 19 Dec 2026 Shorts (dancing plague 1518, dinner in the Iguanodon, Caligula's seashells)
- Looks: troffea, troffea_husband, dancer_1518, dancer_1518b, town_doctor, councillor_1518, minstrel, hawkins, richard_owen, guest_1853, guest_1853b, miner_1878, caligula, legionary, legionary_2, legionary_nohelm.
- Things: red_shoes, dance_stage (front), chronicle (label = number on the page), iguanodon (label "" horn on nose, "thumb", "stone" grey statue, "mould" = open-top shell: FRONT thing, people behind it at y about 0.07 above the mould's y with s 0.62 so faces stay above the captions; use shot "wide"), thumb_spike, ptero_invite, menu_card, seashells (label = count), big_shell, helmet_shells, ballista, lighthouse.
- Dancing: action "jump" + pose "cheer"/"wave"/"both_out" reads as frantic dancing. "patient" label "out" works as anyone collapsed on the ground.

## Added 31 Dec 2026 (The Weirdest Habits of Peter the Great)
- Looks: peter_tsar (green coat), peter_worker (red shirt + cap, Grand Embassy disguise), peter_old, witsen, evelyn, strickland, wren, swede_soldier, russian_noble, russian_lady, russian_bishop, messenger, bourgeois (French giant), ruysch, workman_ru.
- Settings: shipyard (Dutch yard with ship ribs + windmill), kunstkamera (cabinet of curiosities), neva (river behind a grassy bank: people stand on land; "neman" puts them in the water).
- Things: wheelbarrow (label broken), peter_cabin (log cabin painted as brick; label "stone" = inside its stone pavilion), eagle_cup (Great Eagle penalty cup), specimen_jar (label "" two-headed sheep, rooster, tooth), window label "broken", painting label landscape/torn/ship (generic, not Napoleon).
- Avoid "paper_scraps" outside pirate stories (it shows text), "tudor_garden" outside Tudor plague stories (red crosses); use georgian_garden.

## Added 31 Dec 2026 Shorts (Empress Anna's Ice Palace, Egyptian sick notes, Uxbridge's leg)
- Looks: empress_anna, golitsyn (jester), avdotya, avdotya_plain, ru_guard, ru_worker, egypt_scribe, egypt_worker, egypt_worker2, egypt_foreman, uxbridge (no hat), uxbridge_old, wellington (cocked_hat; "bicorne" has a French cockade), monsieur_paris, madame_paris, king_prussia, army_surgeon. Head: jester.
- Settings: ice_palace (winter night, ice palace, snow), ice_room (inside: ice-block walls), valley_kings (cliffs + tomb door), egypt_village (Deir el-Medina mud-brick street).
- Things: ice_bed, ice_elephant (sprays water), cage_top (front, on an elephant's back: elephant y 0.8 s 1.25 -> cage y 0.555, people y 0.55 s 0.55), ice_fireplace, ice_cupboard, ice_block, sheepskin, pearl_necklace, reindeer, goat, ostracon (label "case" = museum case), scorpion, sore_eye, willow, wood_chair, furnace. "gravestone" takes a label (e.g. "THE LEG").

## Added 1 Jan 2027 (The Weirdest Habits of Elizabeth I)
- Looks: elizabeth (white painted face, red curls, crown, lace ruff + pearls), elizabeth_plain, elizabeth_young, elizabeth_wigless (grey hair, no wig/makeup), elizabeth_old, melville, aylmer (bishop), fenotus (doctor), oxford, essex, essex_muddy, cecil, dudley, egerton, hentzner, lady_in_waiting, lady_in_waiting_2, mary_scots, jonson, aubrey. Skin "white" (painted face). Jewel "ruff" / "ruff_pearls" (Elizabethan lace ruff).
- Things: virginals (keyboard with music notes), holly_bush (actor dressed as a bush), mermaid (lake float with Triton), cushions, portrait_queen (label "young" = Mask of Youth, "old" = wrinkled grey queen).
- "calendar" shows Roman names: for "N years" use sign label "7 YEARS". A look's own head overrides a per-person "head".

## Added 1 Jan 2027 Shorts (Darwin's rhea, Coolidge's raccoon, Great Wall sticky rice)
- Looks: darwin_young, cambridge_student, cambridge_student_2, martens, beagle_sailor, coolidge, grace_coolidge, ms_farmer, ming_worker, ming_worker_2, rice_farmer, zhang (modern scientist), restorer.
- Settings: white_house (north front, lawn), coolidge_room (1920s room with fireplace), great_wall (wall over green hills), lab_modern.
- Things: rhea (label "parts" = rescued head/legs/wing on a plate, "stuffed" = museum specimen with plaque), owl (label "plate" = roasted), puma, raccoon (label crate/plate/bath/bulb/leash/collar ("REBECCA")/crown/lap), lightbulb (label loose), houseplant (label spilled), rac_meal, rice_pot, rice_bowl, mortar_tub, stone_bridge, crystals, brick_weed (insert y ~1.14 so the weed sits below the captions), bulldozer, ming_tomb.
- Food on a dining_table (front, y 0.93, s 1.3) reads best at y 0.8, s 1.0-1.2. Don't give a standing person "y" 0.86 with a front pot: they get huge; leave y out and put the pot at y 0.97, s 1.6.

## Added 2 Jan 2027 (Weird Things Victorians Did Every Day)
- Looks: kingsley, nathaniel_ward, fern_lady, fern_lady_2, fern_lady_3, victoria_young, victoria_bathing, martha_gunn, dipper, harvey_adams, moustache_man, moustache_man_2, tom_smith, walter_smith, matilda, william_morris, jennings, visitor_1851, visitor_1851b, ice_jack, street_kid, street_kid_2, carlo_gatti, agnes_marshall.
- Settings: seaside (beach, pier, distant bathing machines), crystal_hall (Crystal Palace 1851 interior), fern_dell (Devon cliff + ferny valley). For people in the water use bg "sea" + a front water_splash.
- Things: fern (label wild/rare), wardian_case, chrysalis_bottle, fern_china (label tea/pot/biscuit/bench), moustache_cup (label steam/left), wax_tin, cracker (label snap/bonbon), snap_strips, love_note (label text), paper_hat, bathing_machine (label hood/royal/flag/hut/coop), green_dress, green_paper (label flowers), waltz_print, monkey_closet, penny_kit, penny, penny_lick (label lick/dirty/empty), ice_cart (label sign text), waffle_cone, germs (label tb), rinse_bucket. Held versions that don't hide faces: cone_held, lick_held.
- "merchant" wears a turban: use visitor_1851 for a Victorian trader. Cards must have narration text (silent segments never get a vo json and workers wait forever).

## Added 2 Jan 2027 Shorts (Montgolfier balloon animals, Edison's hello, Beethoven's coffee)
- Looks: montgolfier_joseph, montgolfier_etienne, pilatre, bell, bell_old, edison, telegraph_boss, phone_lady, beethoven (new hair "wild" = bushy messy hair), beethoven_cook, schindler.
- Settings: balloon_sky (sky over Versailles, tiny palace far below), woods (forest clearing), telegraph_office (1870s brick office with wires), beethoven_room (messy green Vienna room, papers on the floor).
- Things: balloon (blue-gold Montgolfier balloon with cage; label "rip"; s ~0.5 fits a Short), wicker_cage (label "animals" / "broken"), sheep (label kick/hero/scared), duck, bonfire (straw, old shoes, meat, smoke), old_shoes, rotten_meat, old_phone (1870s wall phone; label "ring"), phone_book (label "LINE|LINE"), coffee_beans (60 beans on a dish; label = big number), coffee_bean, glass_coffee_maker, piano (label coffee).
- "love_letter" has a red heart seal: for a business letter use journal_page with a label.
