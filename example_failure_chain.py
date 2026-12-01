# Build to Survive - TEST Short in the new "failure chain" style: How a Clay Pot Becomes a Fridge (zeer pot)
SKY = "#3C9AD6"
TITLE = ["HOW A CLAY POT", "BECOMES A FRIDGE"]
KEYWORDS = ["sand", "water", "cloth", "shade", "evaporates", "heat", "fridge", "cooler"]
CAPTION_WORDS = 2
FULLSCREEN = True
CLAY, CLAY2, SAND, WETSAND = "#C46A3C", "#B05A30", "#E3C58A", "#9C7A4E"
CX, CY = 5.0, 5.0


def tomatoes(z, id="tom", r=0.5, size=0.38):
    pts = [(-0.25, -0.2), (0.25, -0.15), (0.0, 0.25), (-0.2, 0.3), (0.3, 0.3)]
    return [rock(CX + a * r * 2, CY + b * r * 2, z, size, color="#E53935", id=f"{id}{i}") for i, (a, b) in enumerate(pts)]


TOMS = [f"tom{i}" for i in range(5)]
# distant scenery along the horizon (FULLSCREEN backdrop: drawn small and far, never covers the build)
BACKDROP = [tree(-9, 3, 0, 1.4, "palm", id="b1"), tree(-7.5, 4.5, 0, 1.2, "palm", id="b2"), cone(-3, 0, 0, 4.5, 2.2, color="#E0C080", id="b3"),
            cone(6, -6, 0, 6.0, 2.6, color="#DDBB7A", id="b4"), tree(8, 4, 0, 1.3, "palm", id="b5"), rock(3, 6, 0, 1.4, color="#C79A5E", id="b6"),
            box(-12, -4, 0, 2.5, 2.0, 1.8, color="#D9B77A", id="b7"), roof(-12, -4, 1.8, 2.5, 2.0, 0.8, color="#A0623A", style="flat", id="b8"),
            tree(12, -1, 0, 1.0, "bush", id="b9")]
# a few near props on the ground (they share the build's scale)
NEAR = [rock(8.5, 8.0, 0, 0.5, color="#B4874E", id="n1"), tree(1.2, 8.8, 0, 0.6, "bush", id="n2"), rock(9.0, 1.0, 0, 0.4, color="#C79A5E", id="n3")]

B = [
    beat("You live in the desert, and the sun is cooking your food.",
         ground(-15, -15, 40, 40, "desert", depth=2.4), sun(), fx("heat"),
         *tomatoes(0.0, r=0.8, size=0.6), person(2.4, 2.6, 0, 1.6, pose="sweat", jacket="#E8A317", id="me"),
         *NEAR),
    beat("So you put them in a clay pot.",
         cyl(CX, CY, 0, 0.95, 1.7, color=CLAY, top="#7A3E20", id="inner"), *tomatoes(1.55), focus(CX, CY, 1.0, 1.5), remove("me")),
    beat("But the sun bakes the pot like an oven.",
         arrows([(CX - 3.5, CY + 3.5, 4.5), (CX - 0.9, CY + 0.9, 1.6)], "#E74C3C", 10, id="heat1"),
         arrows([(CX + 3.5, CY - 3.5, 4.5), (CX + 0.9, CY - 0.9, 1.6)], "#E74C3C", 10, id="heat2"),
         act(TOMS, "shake", amp=0.06, dur=2.0)),
    beat("So you pour water over it. Evaporating water pulls heat away, like sweat.",
         remove("heat1", "heat2"), water(CX - 1.5, CY - 1.5, 0.02, 3.0, 3.0, color="#5DADE2", id="puddle"),
         arrows([(CX + 0.9, CY + 0.2, 0.8), (CX + 1.5, CY + 0.4, 2.6)], "#4FC3F7", 8, id="ev1"),
         arrows([(CX + 0.2, CY + 0.9, 0.8), (CX + 0.4, CY + 1.5, 2.6)], "#4FC3F7", 8, id="ev2"),
         label("EVAPORATION", CX + 1.4, CY + 0.4, 2.4, dx=200, dy=-120, id="lbl")),
    beat("But the water runs straight into the sand, and in an hour, the pot is dry again.",
         act("puddle", "fade", at=0.5, dur=1.5), act(["ev1", "ev2"], "fade", at=1.0, dur=1.0), remove("lbl")),
    beat("So you stand the pot inside a bigger pot, and fill the gap with sand.",
         cyl(CX, CY, 0, 1.55, 1.45, color=CLAY2, top=SAND, id="outer"), focus(CX, CY, 1.0, 1.4),
         label("SAND", CX + 1.2, CY - 0.9, 1.45, dx=220, dy=-140, id="lbl")),
    beat("Then you soak the sand. Now it holds water for the whole day.",
         cyl(CX, CY, 0, 1.55, 1.45, color=CLAY2, top=WETSAND, id="outer"),
         arrows([(CX + 1.2, CY - 1.0, 3.2), (CX + 1.2, CY - 1.0, 1.5)], "#4FC3F7", 9, id="pour"),
         label("WET SAND", CX + 1.2, CY - 0.9, 1.45, dx=220, dy=-140, id="lbl")),
    beat("But hot air still blows in through the open top.",
         remove("pour", "lbl"), arrows([(CX + 3.8, CY - 2.0, 3.0), (CX + 0.2, CY, 1.9)], "#E74C3C", 10, id="hotair"),
         act(TOMS, "shake", amp=0.05, dur=1.6)),
    beat("So you cover it with a wet cloth.",
         remove("hotair", *TOMS), cyl(CX, CY, 1.7, 1.0, 0.08, color="#F2EEE3", top="#DCD6C8", id="cloth"),
         label("WET CLOTH", CX, CY, 1.8, dx=-240, dy=-160, id="lbl")),
    beat("But next to your tent, the air is still and damp, so the water can't evaporate.",
         remove("lbl"), roof(0.3, 7.6, 0, 2.4, 2.0, 1.6, color="#2E86C1", style="gable_x", id="tent"),
         act(["inner", "outer", "cloth"], "move", dx=-1.8, dy=0.6, at=0.1, dur=1.0),
         label("NO BREEZE", 3.2, 5.6, 1.6, dx=220, dy=-200, id="lbl")),
    beat("So you move it into the shade, where a dry breeze can blow past.",
         remove("lbl"), act(["inner", "outer", "cloth"], "move", dx=3.8, dy=-2.0, at=0.1, dur=1.2),
         tree(6.0, 1.4, 0, 1.4, "round", id="shade"),
         arrows([(10.8, 1.2, 1.0), (8.6, 2.8, 1.0)], "#FFFFFF", 9, id="breeze")),
    beat("Now the water evaporates all day, pulling heat out. Inside, it gets up to fourteen degrees cooler.",
         arrows([(8.0, 3.2, 1.0), (8.4, 3.0, 3.0)], "#4FC3F7", 8, id="ev3"),
         arrows([(6.6, 4.6, 1.0), (6.3, 5.0, 3.0)], "#4FC3F7", 8, id="ev4"),
         counter("UP TO 14°C COOLER", id="cnt"), remove("fx_heat")),
    beat("Congratulations, you just built a zeer pot. In the 1990s, Nigerian teacher Mohammed Bah Abba spread this clay fridge across his country. No electricity needed.",
         remove("cnt"), person(5.6, 6.6, 0, 1.6, pose="cheer", jacket="#E8A317", id="me"), fx("sparkle"), overview(0.9)),
]
