MODE = "short"
MOOD = "curious"
SPEED = 1.0
GAP = 0.2
PITCH = 0.96
TITLE = "Ancient Romans Paid a Tax on Pee"
EMPH = ["urine", "tax", "gold", "stink", "white", "pee"]
S = []
def seg(scene, text, **p): S.append((scene, p, text.strip()))
seg("doodle", "In ancient Rome, the most valuable liquid in the city wasn't wine.", bg="roman_street", shot="medium",
    people=[{"look": "roman_senator", "x": 0.5, "emo": "smug", "pose": "sniff", "held": "goblet"}], focus=[0.5, 0.35])
seg("insert", "It was urine.", bg="roman_street", fx="shake", obj={"kind": "pot_urine", "stink": True})
seg("doodle", "Laundry workers called fullers left big pots on street corners, so anyone walking by could fill them up.", bg="roman_street", shot="wide",
    things=[{"kind": "sign", "x": 0.2, "y": 0.78, "s": 1.6, "label": "FULLER"}, {"kind": "pot_urine", "x": 0.62, "y": 0.9, "s": 1.6, "front": True, "stink": True}],
    people=[{"look": "peasant_man", "x": 0.62, "emo": "bliss", "pose": "hold2", "y": 0.86}, {"look": "noble_man", "x": 0.88, "emo": "worried", "pose": "pinch_nose", "y": 0.84}, {"look": "roman_young", "x": 0.33, "emo": "neutral", "y": 0.82, "s": 0.95}], focus=[0.6, 0.6])
seg("doodle", "Then they soaked the city's dirty togas in stale urine, and stomped on them with their bare feet.", bg="fullery", shot="medium",
    things=[{"kind": "toga_pile", "x": 0.15, "y": 0.8, "s": 1.3}, {"kind": "vat", "x": 0.55, "y": 1.0, "s": 2.6, "front": True, "stink": True}],
    people=[{"look": "roman_worker", "x": 0.55, "emo": "disgust", "pose": "both_out", "action": "stomp", "y": 0.98}], focus=[0.5, 0.45])
seg("insert", "The ammonia lifted the dirt, and your toga came back bright white.", bg="fullery", obj={"kind": "toga_clean", "sparkle": True, "s": 1.7, "y": 0.66})
seg("doodle", "It was such big business that Emperor Vespasian put a tax on it.", bg="throne_room", shot="medium",
    things=[{"kind": "throne", "x": 0.42, "y": 0.9, "s": 2.2}, {"kind": "tax_tablet", "x": 0.78, "y": 0.86, "s": 1.6, "bob": True}, {"kind": "coins", "x": 0.75, "y": 0.95, "s": 1.6}],
    people=[{"look": "emperor", "x": 0.42, "emo": "smug", "pose": "point"}], focus=[0.55, 0.4])
seg("doodle", "His son Titus told him the tax was disgusting.", bg="throne_room", shot="medium",
    people=[{"look": "roman_young", "x": 0.32, "emo": "disgust", "pose": "pinch_nose", "stink": True}, {"look": "emperor", "x": 0.74, "emo": "neutral", "pose": "hold", "held": "tax_tablet"}], focus=[0.35, 0.4])
seg("doodle", "So Vespasian held a gold coin under his nose, and asked if it smelled.", bg="throne_room", shot="close",
    things=[{"kind": "big_coin", "x": 0.42, "y": 0.66, "s": 0.9, "front": True, "sparkle": True}],
    people=[{"look": "emperor", "x": 0.82, "emo": "smug", "pose": "offer"}, {"look": "roman_young", "x": 0.22, "emo": "worried", "pose": "sniff"}], focus=[0.5, 0.4])
seg("doodle", "Titus said no.", bg="throne_room", shot="close",
    people=[{"look": "roman_young", "x": 0.5, "emo": "sad", "pose": "shrug", "action": "shake"}], focus=[0.5, 0.3])
seg("doodle", "And the emperor smiled: yet it comes from urine.", bg="throne_room", shot="medium",
    things=[{"kind": "pot_urine", "x": 0.25, "y": 0.92, "s": 1.5, "front": True, "stink": True}, {"kind": "big_coin", "x": 0.78, "y": 0.6, "s": 0.9, "front": True, "sparkle": True}],
    people=[{"look": "emperor", "x": 0.5, "emo": "laugh", "pose": "both_out"}], focus=[0.5, 0.4])
seg("insert", "That joke is why people still say money doesn't stink.", bg="roman_street", obj={"kind": "big_coin", "spin": True, "sparkle": True})
seg("doodle", "The poet Catullus even mocked a Spanish man for teeth that were too white, joking that he scrubbed them with his own urine.", bg="roman_street", shot="medium",
    things=[{"kind": "scroll_open", "x": 0.3, "y": 0.92, "s": 1.2, "front": True}],
    people=[{"look": "poet", "x": 0.28, "emo": "laugh", "pose": "point"}, {"look": "noble_man", "x": 0.74, "emo": "grin", "pose": "brush", "held": "twig_brush", "sparkle_teeth": True}], focus=[0.6, 0.35])
seg("doodle", "So in ancient Rome, a bright white smile could be very suspicious.", bg="roman_street", shot="close",
    people=[{"look": "noble_man", "x": 0.5, "emo": "grin", "sparkle_teeth": True}], fx="sparkle", focus=[0.5, 0.3])
