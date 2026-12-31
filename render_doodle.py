"""Doodle-style renderer (Historical-Doodle look) for Midnight Witness Shorts (1080x1920) and long videos (1920x1080).

Run inside a folder with script.py and vo/ (from tts_all.py).
script.py defines: MODE = "short" | "long", MOOD = "curious" | "dark", optional SPEED/GAP/VOICE (read by tts_all.py),
S = list of (scene, params, narration) built with seg(...).

Scene kinds
  "doodle": bg (see doodle.background), people=[{look, x (0-1), emo, pose, held, facing, s (size mult), dx}],
            things=[[kind, x (0-1), y (0-1 of H), scale]], shot "wide"|"medium"|"close", focus [x, y] (0-1) for the
            slow camera push-in, zoom "in"|"out", fx "smoke"|"sparkle"|"steam"|"rays"|"shake"|"dark"|"flash".
  "card":   parchment title card for long videos: title, small (kicker).

Usage:
  python3 render_doodle.py one N        # render one segment (for checking)
  python3 render_doodle.py work k n     # worker k of n (waits for vo/NNN.wav.json)
  python3 render_doodle.py final        # concat + music + voice -> out.mp4 and timeline.json
"""
import cairo, json, os, subprocess, sys, time, math, random, re
ENG = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ENG)
import doodle as d
from gfx import ease
exec(open("script.py").read())
MODE = globals().get("MODE", "short")
W, H = (1080, 1920) if MODE == "short" else (1920, 1080)
FPS = 30
LEAD = 0.15
FONTS = os.path.expanduser("~/.fonts")


def seg_dur(i):
    if not os.path.exists(f"vo/{i:03d}.wav.json"): return 2.5   # not voiced yet (render can start while TTS runs)
    m = json.load(open(f"vo/{i:03d}.wav.json"))
    if not m["dur"]: return 2.5
    return round(max(1.6, LEAD + m["dur"]), 3)


def durs_starts():
    durs = [round(round(seg_dur(i) * FPS) / FPS, 6) for i in range(len(S))]
    return durs, [sum(durs[:i]) for i in range(len(S))]


def ass_time(x):
    x = max(0, x); return f"{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}"


EMPH = set(w.lower() for w in globals().get("EMPH", []))


def make_ass(i, path):
    size = 108 if MODE == "short" else 78
    y = int(H * (0.665 if MODE == "short" else 0.82))
    hdr = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: W,Bebas Neue,{size},&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,1,0,1,7,3,5,40,40,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ev = []
    m = json.load(open(f"vo/{i:03d}.wav.json"))
    per_chunk = 1 if MODE == "short" else 3
    for st, en, txt in m["sents"]:
        words = txt.split()
        chunks = [" ".join(words[k:k + per_chunk]) for k in range(0, len(words), per_chunk)]
        weights = [len(re.sub(r"[^A-Za-z0-9]", "", c)) + 2 for c in chunks]
        tot = sum(weights); cur = st
        for c, wgt in zip(chunks, weights):
            dd = (en - st) * wgt / tot
            core = re.sub(r"\.(?!\d)", "", re.sub(r"[^A-Za-z0-9$%,'. ]", "", c)).upper()
            hl = bool(re.search(r"[0-9$%]", c)) or any(re.sub(r"[^a-z]", "", w.lower()) in EMPH for w in c.split())
            txt2 = (r"{\c&H3CD7FF&}" if hl else "") + r"{\fscx80\fscy80\t(0,80,\fscx100\fscy100)}" + core
            ev.append(f"Dialogue: 0,{ass_time(LEAD + cur)},{ass_time(LEAD + cur + dd)},W,,0,0,0,,{{\\pos({W // 2},{y})}}{txt2}")
            cur += dd
    open(path, "w").write(hdr + "\n".join(ev) + "\n")


# ------------------------------------------------------------------ scenes
SHOTS = {"wide": (0.70, 0.88), "medium": (1.20, 1.08), "close": (1.80, 1.46)}


class DoodleScene:
    def __init__(self, p, D, idx):
        self.p, self.D, self.idx = p, D, idx
        self.bg = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(self.bg)
        d.background(c, W, H, p.get("bg", "plain"), idx * 7 + 3)
        self.things = [norm_thing(th) for th in p.get("things", [])]
        for th in self.things:      # static props are part of the background (animated or "front" ones are drawn per frame)
            if th["front"] or th["live"]: continue
            d.thing(c, th["kind"], th["x"] * W, th["y"] * H, th["s"] * PS, 0, th["label"])
        self.rnd = random.Random(idx)

    def frame(self, ctx, t):
        p = self.p; u = min(1.0, t / max(self.D, 0.1))
        fx_, fy_ = p.get("focus", [0.5, 0.45])
        zin = p.get("zoom", "in" if self.idx % 3 != 2 else "out") == "in"
        z = 1.0 + 0.14 * (ease(u) if zin else 1 - ease(u))
        ctx.save()
        if p.get("fx") == "shake" and t < 0.5:
            ctx.translate(math.sin(t * 90) * 10 * (1 - t / 0.5), math.cos(t * 70) * 6 * (1 - t / 0.5))
        ctx.translate(fx_ * W, fy_ * H); ctx.scale(z, z); ctx.translate(-fx_ * W, -fy_ * H)
        ctx.set_source_surface(self.bg, 0, 0); ctx.paint()
        for th in self.things:
            if th["live"] and not th["front"]: draw_live(ctx, th, t)
        smul, fy = SHOTS.get(p.get("shot", "medium"), SHOTS["medium"])
        base = H / 1000.0 if MODE == "short" else H / 560.0 * 0.7
        for i, pe in enumerate(p.get("people", [])):
            s = smul * base * pe.get("s", 1.0) * (1.0 if MODE == "short" else 1.0)
            x = pe.get("x", (i + 1) / (len(p["people"]) + 1)) * W
            facing = pe.get("facing", 1 if x < W / 2 else -1)
            kw = {k: v for k, v in pe.items() if k not in ("x", "s", "facing", "y")}
            d.person(ctx, x, H * pe.get("y", fy), s, facing=facing, t=t + i * 0.7, seed=self.idx * 5 + i, **kw)
        for th in self.things:
            if th["front"]: draw_live(ctx, th, t)
        fx = p.get("fx")
        if fx == "smoke":
            d.thing(ctx, "smoke", W * 0.5, H * 0.75, H / 1000, t)
        if fx == "steam":
            d.thing(ctx, "steam", W * 0.5, H * 0.62, H / 700, t)
        if fx == "sparkle":
            for k in range(14):
                ph = (t * 0.7 + k / 14) % 1; x = self.rnd.uniform(0.1, 0.9) * W; y = (0.2 + 0.5 * ((k * 0.37) % 1)) * H
                a = math.sin(ph * math.pi); r = 6 + 10 * a
                ctx.set_source_rgba(1, 0.95, 0.6, a); ctx.new_path(); ctx.move_to(x, y - r * 2); ctx.line_to(x + r * 0.4, y); ctx.line_to(x, y + r * 2); ctx.line_to(x - r * 0.4, y); ctx.close_path(); ctx.fill()
                ctx.new_path(); ctx.move_to(x - r * 2, y); ctx.line_to(x, y + r * 0.4); ctx.line_to(x + r * 2, y); ctx.line_to(x, y - r * 0.4); ctx.close_path(); ctx.fill()
        if fx == "rays":
            for k in range(4):
                ctx.set_source_rgba(1, 0.92, 0.6, 0.13); ctx.new_path(); x0 = W * (0.1 + k * 0.18)
                ctx.move_to(x0, 0); ctx.line_to(x0 + W * 0.08, 0); ctx.line_to(x0 + W * 0.35, H); ctx.line_to(x0 + W * 0.2, H); ctx.close_path(); ctx.fill()
        ctx.restore()
        if fx == "dark":
            ctx.set_source_rgba(0.02, 0.02, 0.08, 0.45); ctx.paint()
        if fx == "flash" and t < 0.25:
            ctx.set_source_rgba(1, 1, 1, 0.7 * (1 - t / 0.25)); ctx.paint()
        # warm grade + vignette
        g = cairo.RadialGradient(W / 2, H / 2, min(W, H) * 0.3, W / 2, H / 2, max(W, H) * 0.75)
        g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0.05, 0.02, 0, 0.42)
        ctx.set_source(g); ctx.paint()
        watermark(ctx)


PS = H / 1920 * (1.0 if MODE == "short" else 1.6)     # prop scale


def norm_thing(th):
    """things: [kind, x, y, scale, "front"] or {"kind", "x", "y", "s", "front", "stink", "sparkle", "label", "bob", "spin"}"""
    if isinstance(th, dict):
        o = {"kind": th["kind"], "x": th.get("x", 0.5), "y": th.get("y", 0.85), "s": th.get("s", 1.0), "front": th.get("front", False),
             "stink": th.get("stink", False), "sparkle": th.get("sparkle", False), "label": th.get("label"), "bob": th.get("bob", False), "spin": th.get("spin", False)}
    else:
        o = {"kind": th[0], "x": th[1], "y": th[2], "s": th[3] if len(th) > 3 else 1.0, "front": len(th) > 4 and th[4] == "front",
             "stink": False, "sparkle": False, "label": None, "bob": False, "spin": False}
    o["live"] = o["stink"] or o["sparkle"] or o["bob"] or o["spin"] or o["kind"] in ("smoke", "steam", "lamp", "candle")
    return o


def draw_live(ctx, th, t):
    x, y, sc = th["x"] * W, th["y"] * H, th["s"] * PS
    if th["bob"]: y += math.sin(t * 3) * 12 * sc
    ctx.save()
    if th["spin"]: ctx.translate(x, y - 110 * sc); ctx.scale(abs(math.cos(t * 2.5)) * 0.8 + 0.2, 1); ctx.translate(-x, -(y - 110 * sc))
    d.thing(ctx, th["kind"], x, y, sc, t, th["label"])
    ctx.restore()
    if th["stink"]: d.stink_lines(ctx, x, y - 175 * sc, 120 * sc, t)
    if th["sparkle"]:
        for k in range(5):
            ph = (t * 1.2 + k / 5) % 1; a = math.sin(ph * math.pi)
            d.star(ctx, x + math.cos(k * 1.3) * 150 * sc, y - 120 * sc + math.sin(k * 2.1) * 110 * sc, (14 + 16 * a) * sc, (1, 0.97, 0.7), a)


class InsertScene(DoodleScene):
    """close-up of one object filling the frame (like the reference's object shots): p = obj (thing dict), bg, fx"""
    def __init__(self, p, D, idx):
        q = dict(p); obj = dict(q.pop("obj")); obj.setdefault("x", 0.5); obj.setdefault("y", 0.62 if MODE == "short" else 0.78)
        obj.setdefault("s", 3.2 if MODE == "short" else 2.0); obj.setdefault("front", True)
        q["things"] = list(q.get("things", [])) + [obj]; q.setdefault("focus", [0.5, 0.5])
        super().__init__(q, D, idx)
        blur = cairo.ImageSurface(cairo.FORMAT_ARGB32, W // 12, H // 12); bc = cairo.Context(blur); bc.scale(1 / 12, 1 / 12); bc.set_source_surface(self.bg, 0, 0); bc.paint()
        self.bg = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(self.bg); c.scale(12, 12); c.set_source_surface(blur, 0, 0); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint()


class CardScene:
    def __init__(self, p, D, idx): self.p, self.D, self.idx = p, D, idx

    def frame(self, ctx, t):
        d.background(ctx, W, H, "plain", self.idx)
        a = ease(min(1, t / 0.5))
        ctx.select_font_face("DM Serif Display"); sz = H * 0.11
        ctx.set_font_size(sz); txt = self.p.get("title", ""); tw = ctx.text_extents(txt).x_advance
        if tw > W * 0.86: sz *= W * 0.86 / tw; ctx.set_font_size(sz); tw = ctx.text_extents(txt).x_advance
        ctx.set_source_rgba(0.25, 0.12, 0.08, a); ctx.move_to(W / 2 - tw / 2, H * 0.52); ctx.show_text(txt)
        if self.p.get("small"):
            ctx.select_font_face("Special Elite"); ctx.set_font_size(H * 0.04); tw = ctx.text_extents(self.p["small"]).x_advance
            ctx.set_source_rgba(0.55, 0.2, 0.15, a); ctx.move_to(W / 2 - tw / 2, H * 0.38); ctx.show_text(self.p["small"])
        watermark(ctx)


def watermark(ctx):
    ctx.save(); ctx.select_font_face("DM Serif Display"); fs = H * (0.026 if MODE == "short" else 0.034)
    ctx.set_font_size(fs); txt = "Midnight Witness"; tw = ctx.text_extents(txt).x_advance
    x = W * 0.94 - tw; y = H * (0.07 if MODE == "short" else 0.08)
    ctx.move_to(x, y); ctx.text_path(txt); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.set_line_width(4); ctx.stroke_preserve()
    ctx.set_source_rgba(1, 0.95, 0.85, 0.55); ctx.fill(); ctx.restore()


def make(scn, p, D, idx):
    if scn == "card": return CardScene(p, D, idx)
    if scn == "insert": return InsertScene(p, D, idx)
    return DoodleScene(p, D, idx)


def render(i):
    os.makedirs("segs", exist_ok=True)
    out = f"segs/{i:03d}.mp4"
    if os.path.exists(out): return
    durs, _ = durs_starts(); D = durs[i]; n = int(round(D * FPS))
    scn, p, t = S[i]
    obj = make(scn, p, D, i)
    ass = f"segs/{i:03d}.ass"; make_ass(i, ass)
    vf = f"format=yuv420p,eq=saturation=1.06:contrast=1.03,ass={ass}:fontsdir={FONTS}"
    tmp = f"segs/{i:03d}.tmp.mp4"
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-vf", vf, "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-maxrate", "6M", "-bufsize", "12M", "-pix_fmt", "yuv420p", "-g", "60", tmp]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    for f in range(n):
        ctx.save(); ctx.set_source_rgb(0, 0, 0); ctx.paint(); obj.frame(ctx, f / FPS + (0.6 if i == 0 else 0)); ctx.restore()
        surf.flush(); pr.stdin.write(surf.get_data())
    pr.stdin.close()
    if pr.wait() == 0: os.rename(tmp, out)
    else: print("FAIL", i, flush=True)


def final():
    import numpy as np, soundfile as sf
    from scipy.signal import resample_poly
    durs, starts = durs_starts(); T = sum(durs)
    open("concat.txt", "w").write("".join(f"file 'segs/{i:03d}.mp4'\n" for i in range(len(S))))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "concat.txt", "-c", "copy", "video_only.mp4"], check=True)
    SR = 44100; N = int(T * SR) + SR
    voice = np.zeros(N, np.float32)
    for i in range(len(S)):
        a_, sr = sf.read(f"vo/{i:03d}.wav", dtype="float32")
        if a_.ndim > 1: a_ = a_.mean(1)
        a_ = resample_poly(a_, 147, 80).astype(np.float32)
        o = int((starts[i] + LEAD) * SR); voice[o:o + len(a_)] += a_[:max(0, N - o)]
    voice /= np.abs(voice).max() + 1e-6
    tt = np.arange(N) / SR
    mood = globals().get("MOOD", "curious")
    # gentle "storybook" bed: plucked arpeggio over a soft pad
    base = (130.81, 164.81, 196.0, 261.63) if mood == "curious" else (110.0, 130.81, 164.81, 220.0)
    pad = sum(np.sin(2 * np.pi * f * tt) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.07 * tt + j)) for j, f in enumerate(base[:3]))
    pl = np.zeros(N, np.float32); step = 0.32 if mood == "curious" else 0.45
    seq = [0, 2, 1, 3, 2, 1] if mood == "curious" else [0, 1, 2, 1]
    for k, s0 in enumerate(np.arange(0, T, step)):
        o = int(s0 * SR); L = min(int(0.6 * SR), N - o)
        if L <= 0: break
        x = np.arange(L) / SR; f = base[seq[k % len(seq)]] * 2
        pl[o:o + L] += (np.sin(2 * np.pi * f * x) + 0.3 * np.sin(4 * np.pi * f * x)) * np.exp(-x * 7)
    mus = 0.5 * pad / (np.abs(pad).max() + 1e-6) + pl / (np.abs(pl).max() + 1e-6)
    # soft whoosh at each cut
    wh = np.zeros(N, np.float32); rng = np.random.default_rng(2)
    for s0 in starts[1:]:
        o = int((s0 - 0.12) * SR); L = int(0.35 * SR)
        if o < 0 or o + L > N: continue
        x = np.arange(L) / L; env = np.sin(np.pi * x) ** 2
        wh[o:o + L] += (rng.standard_normal(L) * env * 0.5).astype(np.float32)
    from scipy.signal import butter, lfilter
    b, a = butter(2, [300 / (SR / 2), 3000 / (SR / 2)], btype="band"); wh = lfilter(b, a, wh).astype(np.float32)
    duck = 1.0 - 0.55 * (np.convolve(np.abs(voice), np.ones(4410) / 4410, mode="same") > 0.02)
    mix = voice * 0.95 + 0.11 * mus * duck + 0.35 * wh
    mix /= np.abs(mix).max() + 1e-6
    sf.write("mix.wav", np.stack([mix, mix], 1).astype(np.float32), SR)
    out = "short.mp4" if MODE == "short" else "video.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "video_only.mp4", "-i", "mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-af", "loudnorm=I=-14:TP=-1.5", "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", out], check=True)
    json.dump({"T": T, "starts": starts}, open("timeline.json", "w"))
    print("FINAL", out, round(T, 1))


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "one":
        t0 = time.time(); render(int(sys.argv[2])); print("t", round(time.time() - t0, 1))
    elif mode == "work":
        k, n = int(sys.argv[2]), int(sys.argv[3])
        for i in range(len(S)):
            if i % n != k: continue
            while not os.path.exists(f"vo/{i:03d}.wav.json"): time.sleep(3)
            t0 = time.time(); render(i); print(i, round(time.time() - t0, 1), flush=True)
        print("WORKER DONE", flush=True)
    elif mode == "final":
        final()
