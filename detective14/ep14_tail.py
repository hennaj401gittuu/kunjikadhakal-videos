# ------------------------------------------------------------------ overlays
BADGE = {'c1': 'സൂചന 1/3', 'c2': 'സൂചന 2/3', 'c3': 'സൂചന 3/3', 'sus': 'സംശയിക്കപ്പെട്ടവർ', 'who': 'ആരാണ് ചെയ്തത്?', 'rev': 'ഉത്തരം'}
def overlays(ctx, t, b):
    sec = b['sec']
    if sec in BADGE:
        q = prog(t, SEC_START[sec] + 0.3, 0.4)
        lab = BADGE[sec]; w = text_w(ctx, lab, 30) + 50
        rrect(ctx, 40, 40, w, 58, 14); ctx.set_source_rgba(0.03, 0.06, 0.18, 0.82*q); ctx.fill()
        rrect(ctx, 40, 40, 10, 58, 4); ctx.set_source_rgba(*hexc('#ffd23f', q)); ctx.fill()
        text(ctx, lab, 40 + w/2 + 5, 80, 30, '#ffffff', alpha=q)
    if b.get('card') and t >= b['t0']:
        q = prog(t, b['t0'] + 0.1, 0.35)
        lab = b['card']; w = text_w(ctx, lab, 58) + 80
        ctx.save(); ctx.translate(W/2, 170 if b.get('timer') else 140); ctx.scale(back(q), back(q))
        rrect(ctx, -w/2, -55, w, 110, 22); ctx.set_source_rgba(0.02, 0.02, 0.06, 0.88); ctx.fill()
        text(ctx, lab, 0, 22, 58, '#ffd23f'); ctx.restore()
    if b.get('timer') and t >= b['tt0'] - 0.25:
        p = clamp((t - b['tt0'])/(b['tt1'] - b['tt0']))
        ctx.rectangle(0, 0, W, 18); ctx.set_source_rgba(0, 0, 0, 0.6); ctx.fill()
        ctx.rectangle(0, 0, W*p, 18); ctx.set_source_rgba(*hexc('#ffd23f')); ctx.fill()
        q = prog(t, b['tt0'] - 0.25, 0.3)
        ctx.save(); ctx.translate(W/2, H - 110); ctx.scale(back(q), back(q))
        rrect(ctx, -360, -48, 720, 96, 48); ctx.set_source_rgba(0.9, 0.12, 0.1, 0.92); ctx.fill()
        for dx in (-300, -278): ctx.rectangle(dx, -20, 12, 40); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
        ftext(ctx, 'വീഡിയോ പോസ് ചെയ്ത് ആലോചിക്കൂ', 22, 15, 36, '#ffffff', 600); ctx.restore()
    if b.get('ans'):
        q = prog(t, b['t0'] + b['d']*0.45, 0.35)
        if q > 0:
            lab = b['ans']; w = text_w(ctx, lab, 52) + 90
            ctx.save(); ctx.translate(W/2, H - 120); ctx.scale(back(q), back(q))
            rrect(ctx, -w/2, -52, w, 104, 22); ctx.set_source_rgba(0.04, 0.24, 0.12, 0.92); ctx.fill()
            ctx.set_source_rgba(*hexc('#2ad06a')); ctx.set_line_width(7); rrect(ctx, -w/2, -52, w, 104, 22); ctx.stroke()
            text(ctx, lab, 0, 18, 52, '#ffffff'); ctx.restore()

def beat_at(t):
    i = 0
    for j, b in enumerate(B):
        if t >= b['t0'] - 0.05: i = j
    return i

def plan(b):
    s0 = b['t0'] - (0.05 if b is not B[0] else b['t0']); s1 = b['end']
    n = len(b['shots']); seg = (s1 - s0)/n; out = []
    for k, nm in enumerate(b['shots']):
        a = s0 + k*seg
        out.append((nm, a, a + seg, max(1, int(seg/2.1))))
    return out

def draw_frame(ctx, t, bi=None):
    i = beat_at(t) if bi is None else bi
    b = B[i]; pl = plan(b)
    for (nm, a, z, nsub) in pl:
        if a <= t < z or (nm, a, z, nsub) == pl[-1]: break
    lt_ = t - a; dur = z - a
    k = sub_index(lt_, dur, nsub); sd = dur/nsub; slt = lt_ - k*sd
    fn, cams = shot(nm, b, t, lt_, dur)
    ctx.save()
    if cams:
        c = cams[k % len(cams)]
        p = clamp(slt/sd)
        drift = ((-1)**(k + i))*14
        cx, cy, z_ = kb(c, p, (drift, 0, 0.05))
        cam(ctx, cx, cy, z_)
    else:
        s = 1 + 0.035*clamp(lt_/max(dur, 0.1)); ctx.translate(W/2, H/2); ctx.scale(s, s); ctx.translate(-W/2, -H/2)
    _ST.clear(); fn(ctx)
    ctx.restore()
    for lab in _ST[:1]: stamp_now(ctx, lab)
    if b.get('flash'):
        ctx.rectangle(0, 0, W, 6); ctx.set_source_rgba(1, 1, 1, 0)
    overlays(ctx, t, b)

def frame(ctx, t):
    i = beat_at(t); b = B[i]
    draw_frame(ctx, t, i)
    if i > 0 and B[i-1]['sec'] != b['sec'] and t < b['t0'] + 0.45 and t >= b['t0'] - 0.05:
        a = 1 - clamp((t - b['t0'] + 0.05)/0.5)
        ctx.push_group(); draw_frame(ctx, min(t, B[i-1]['end'] - 0.01), i - 1); ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    ctx.rectangle(0, 0, W, H); ctx.set_source(rad(W/2, H/2, 500, 1150, [(0, (0, 0, 0, 0)), (1, (0, 0, 0, 0.35))])); ctx.fill()
    if t < 0.6: ctx.set_source_rgba(0, 0, 0, 1 - t/0.6); ctx.paint()
    if t > TOTAL - 0.8: ctx.set_source_rgba(0, 0, 0, clamp((t - (TOTAL - 0.8))/0.8)); ctx.paint()

# ------------------------------------------------------------------ audio
def thunder(dur=2.6):
    n = int(dur*SR); tt = np.arange(n)/SR
    nz = np.random.default_rng(7).standard_normal(n)
    crack = A.lp(nz, 3000)*np.exp(-tt*9)*0.6
    rumble = A.lp(nz, 160)*(np.exp(-tt*1.4))*(1 - np.exp(-tt*20))*2.2
    return crack + rumble
TUNE = [(0.00, 76), (0.16, 79), (0.32, 83), (0.48, 81), (0.72, 79), (0.88, 83), (1.04, 88)]
def ringtone(parrot=False):
    """the thief's phone melody (marimba-like) / the parrot whistling the same tune"""
    out = np.zeros(int(1.7*SR))
    for st, m in TUNE:
        f = A.mtof(m + (5 if parrot else 0))
        if parrot:
            n = int(0.17*SR); tt = np.arange(n)/SR; fr = f*(1 + 0.05*np.sin(np.pi*tt/0.17) + 0.012*np.sin(2*np.pi*34*tt)); y = (np.sin(2*np.pi*np.cumsum(fr)/SR) + 0.25*np.sin(4*np.pi*np.cumsum(fr)/SR))*np.sin(np.pi*tt/0.17)**0.6*0.5
        else: y = A.pluck(f, 0.5, dec=6)*0.8 + A.bell(f*2, 0.5, 7)*0.2
        A.add(out, y, int(st*SR))
    return out
def sting():
    out = np.zeros(int(2.2*SR))
    for f in (146.8, 174.6, 220.0, 293.7): A.add(out, A.pluck(f, 2.0, dec=1.2)*0.5, 0)
    A.add(out, A.bell(587.3, 1.8, 2.0)*0.3, int(0.05*SR))
    n = int(1.0*SR); tt = np.arange(n)/SR; A.add(out, A.lp(np.random.default_rng(1).standard_normal(n), 200)*np.exp(-tt*4)*0.8, 0)
    return out
def bark():
    n = int(0.22*SR); tt = np.arange(n)/SR; f = 520*np.exp(-tt*4)
    y = np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*14)*(1 - np.exp(-tt*300))
    y += A.hp(np.random.default_rng(2).standard_normal(n), 900)*np.exp(-tt*25)*0.25
    return y*0.8
def softtick():
    n = int(0.05*SR); tt = np.arange(n)/SR; return np.sin(2*np.pi*1500*tt)*np.exp(-tt*90)*0.35
def rain_noise(dur):
    n = int(dur*SR); nz = np.random.default_rng(3).standard_normal(n)
    return (A.lp(nz, 5000) - A.lp(nz, 900))*0.12

def glass_crash():
    n = int(1.6*SR); tt = np.arange(n)/SR; rng = np.random.default_rng(9)
    out = A.hp(rng.standard_normal(n), 2500)*np.exp(-tt*5)*0.7
    for k in range(14):
        f = rng.uniform(2500, 7000); st = int(rng.uniform(0, 0.6)*SR); m = int(0.25*SR)
        A.add(out, np.sin(2*np.pi*f*np.arange(m)/SR)*np.exp(-np.arange(m)/SR*25)*0.25, st)
    return out

def train_noise(dur):
    n = int(dur*SR); tt = np.arange(n)/SR; rng = np.random.default_rng(4); out = A.bp(rng.standard_normal(n), 250, 1400)*0.05
    k = 0.0
    while k < dur - 0.4:
        for dt, g in ((0, 0.5), (0.13, 0.35)):
            m = int(0.09*SR); A.add(out, A.bp(rng.standard_normal(m), 300, 1800)*np.exp(-np.arange(m)/SR*45)*g, int((k + dt)*SR))
        k += 0.62
    return out*np.minimum(1, np.minimum(tt/0.5, (dur - tt)/1.2))
def brake():
    n = int(1.5*SR); tt = np.arange(n)/SR; f = 2300 - 700*tt + 40*np.sin(2*np.pi*23*tt)
    y = (np.sin(2*np.pi*np.cumsum(f)/SR) + 0.5*np.sin(2*np.pi*np.cumsum(f*1.51)/SR))*0.22 + A.hp(np.random.default_rng(6).standard_normal(n), 2500)*0.10
    return y*np.minimum(1, tt*9)*np.clip((1.5 - tt)/0.5, 0, 1)
def jingle():
    out = np.zeros(int(1.6*SR)); rng = np.random.default_rng(8)
    for k in range(26): A.add(out, A.bell(rng.uniform(3200, 5200), 0.3, 14)*0.3, int(rng.uniform(0, 1.2)*SR))
    return out

def mystery_bed(dur):
    n = int(dur*SR); y = np.zeros(n)
    prog_ = [(50, [62, 65, 69]), (46, [62, 65, 70]), (48, [64, 67, 72]), (45, [61, 64, 69])]   # D minor (ep 5)
    pat = [0, 2, 1, 2, 0, 1, 2, 1]
    step = 0.42; k = 0
    while k*step < dur:
        bar = (k // 16) % 4; root, ch = prog_[bar]
        m = ch[pat[k % 8] % 3] + (12 if k % 16 in (6, 14) else 0)
        A.add(y, A.pluck(A.mtof(m), 0.6, dec=7, bright=0.6)*(0.45 if k % 2 else 0.6), int(k*step*SR))
        if k % 16 == 0: A.add(y, A.bell(A.mtof(ch[2] + 12), 3.0, 1.2)*0.12, int((k*step + 0.21)*SR))
        k += 1
    blk = 16*step*4
    for j in range(int(dur/blk) + 1):
        for bi_, (root, ch) in enumerate(prog_):
            st = j*blk + bi_*16*step
            if st >= dur: break
            A.add(y, A.pad([A.mtof(c + 12) for c in ch], 16*step + 0.6)*0.10, int(st*SR))
    return y

def build_audio(path):
    n = int((TOTAL + 1)*SR); v = np.zeros(n); fx = np.zeros(n); tune = np.zeros(n)
    for b in B:
        y, sr = sf.read(b['wav']); y = y if y.ndim == 1 else y.mean(1); A.add(v, y, int(b['t0']*SR))
    for i, b in enumerate(B):
        if i and B[i-1]['sec'] != b['sec']: A.add(fx, sfx2('whoosh')*0.45, int((b['t0'] - 0.25)*SR))
        for (nm, a, z, nsub) in plan(b):
            if a > b['t0'] + 0.3: A.add(fx, sfx2('whoosh')*0.12, int((a - 0.1)*SR))
            if False:
                A.add(fx, rain_noise(z - a)*0.8, int(a*SR))
        pass
        pass
        if b.get('sfx') == 'sting': A.add(fx, sting()*0.6, int((b['t0'] + 0.05)*SR))
        if b.get('sfx') == 'thunder': A.add(fx, A.hp(thunder(), 150)*0.5, int((b['t0'] + 0.4)*SR)); A.add(fx, rain_noise(b['end'] - b['t0'] + 8)*0.5, int(b['t0']*SR))
        if b.get('sfx') == 'train': A.add(fx, train_noise(min(7.0, b['end'] - b['t0'] + 1.0))*0.5, int(max(0, b['t0'] - 0.2)*SR))
        if b.get('sfx') == 'brake': A.add(fx, brake()*0.55, int((b['t1'] - 0.15)*SR))
        if b.get('sfx') == 'brake_phone': A.add(fx, A.bp(brake(), 700, 3200)*0.5, int((b['t1'] + 0.1)*SR))
        if b.get('sfx') == 'click':
            n_ = int(0.06*SR); tt_ = np.arange(n_)/SR; A.add(fx, A.hp(np.random.default_rng(2).standard_normal(n_), 1500)*np.exp(-tt_*80)*0.8, int((b['t1'] - 0.1)*SR))
        if b.get('sfx') == 'generator':
            n_ = int(3.5*SR); tt_ = np.arange(n_)/SR; y_ = A.bp(np.random.default_rng(4).standard_normal(n_), 300, 1400)*0.25*(0.6 + 0.4*np.sign(np.sin(2*np.pi*13*tt_)))*np.minimum(1, tt_*2)*np.clip((3.5 - tt_)/1.0, 0, 1)
            A.add(fx, y_, int((b['t0'] + 3.0)*SR))
        if b.get('sfx') == 'bells': A.add(fx, jingle()*0.4, int((b['t0'] + 0.2)*SR))
        if b.get('sfx') == 'ping':
            A.add(fx, A.bell(1568.0, 0.4, 9)*0.35, int((b['t0'] + 0.3)*SR)); A.add(fx, A.bell(2093.0, 0.5, 9)*0.35, int((b['t0'] + 0.42)*SR))
        if b.get('sfx') == 'waves':
            n_ = int(min(14.0, b['end'] - b['t0'] + 6)*SR); tt_ = np.arange(n_)/SR
            y_ = A.bp(np.random.default_rng(12).standard_normal(n_), 300, 2500)*0.22*(0.45 + 0.55*np.sin(np.pi*tt_/3.2)**2)*np.minimum(1, tt_)*np.clip((n_/SR - tt_)/2.0, 0, 1)
            A.add(fx, A.hp(y_, 150), int(b['t0']*SR))
        if b.get('sfx') == 'cheer':
            rng = np.random.default_rng(11)
            for k in range(26):
                n_ = int(0.03*SR); tt_ = np.arange(n_)/SR
                A.add(fx, A.hp(rng.standard_normal(n_), 1200)*np.exp(-tt_*120)*0.35, int((b['t0'] + 0.3 + k*0.11 + rng.uniform(0, 0.05))*SR))
        if b.get('sfx') == 'boom':
            rng = np.random.default_rng(5)
            for k in range(9):
                n_ = int(0.5*SR); tt_ = np.arange(n_)/SR
                y_ = (A.lp(rng.standard_normal(n_), 1200)*np.exp(-tt_*9) + A.hp(rng.standard_normal(n_), 2000)*np.exp(-tt_*40)*0.5)*0.7
                A.add(fx, y_, int((b['t0'] + 1.2 + k*0.55 + rng.uniform(0, 0.15))*SR))
        if b.get('sfx') == 'trumpet':
            n_ = int(1.3*SR); tt_ = np.arange(n_)/SR; f_ = 520 + 180*np.sin(np.pi*tt_/1.3) + 30*np.sin(2*np.pi*7*tt_)
            ph_ = 2*np.pi*np.cumsum(f_)/SR; y_ = (np.sin(ph_) + 0.5*np.sin(2*ph_) + 0.3*np.sin(3*ph_))*np.minimum(1, tt_*12)*np.exp(-tt_*0.8)*(1 - tt_/1.3)
            y_ = y_ + A.hp(np.random.default_rng(3).standard_normal(n_), 1500)*0.15*np.exp(-tt_*2)
            A.add(fx, y_*0.45, int((b['t0'] + b['d'] - 0.2)*SR))
        if b.get('sfx') == 'bark':
            for k in range(4): A.add(fx, bark()*0.5, int((b['t0'] + 0.5 + k*0.45)*SR))
        if b.get('timer'):
            tt = b['tt0']
            while tt < b['tt1']: A.add(fx, softtick(), int(tt*SR)); tt += 0.5
            A.add(fx, sfx2('right')*0.25, int(b['tt1']*SR))
        if b.get('ans'): A.add(fx, sfx2('right')*0.3, int((b['t0'] + b['d']*0.45)*SR))
    bed = mystery_bed(TOTAL + 1)[:n]; bed = A.hp(bed, 150); fx = A.hp(fx, 150)
    def rms_db(x):
        x = x[np.abs(x) > 1e-4]; return 20*np.log10(np.sqrt(np.mean(x**2)) + 1e-9) if len(x) else -120
    vr = rms_db(v); bed = bed*10**((vr - 21 - rms_db(bed))/20)
    env = np.convolve(np.abs(v), np.ones(int(0.25*SR))/int(0.25*SR), mode='same'); duck = 1 - 0.6*np.clip(env/0.03, 0, 1)
    tim = np.ones(n)
    for b in B:
        if b.get('timer'): tim[int(b['tt0']*SR):int(b['tt1']*SR)] = 0.6
    fx = fx*min(1.0, 10**((vr - 9 - rms_db(fx))/20))
    m = int(TOTAL*SR)
    sf.write(path + '.voice.wav', v[:m].astype(np.float32), SR); sf.write(path + '.bed.wav', (bed*duck*tim)[:m].astype(np.float32), SR)
    mix_ = (v + bed*duck*tim + fx)[:m]
    tmp = path + '.tmp.wav'; sf.write(tmp, (mix_/np.abs(mix_).max()*0.9).astype(np.float32), SR)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-af', 'highpass=f=80,loudnorm=I=-15:TP=-1.5:LRA=11', '-ar', '44100', path], check=True); os.remove(tmp)

def meta():
    ch = []
    for sid, lab in SECTIONS:
        if sid == 'rev': continue
        s = SEC_START[sid]; ch.append(('%02d:%02d' % (int(s)//60, int(s) % 60), lab))
    return dict(total=TOTAL, chapters=ch)

def render_part(part, nparts):
    fps = 30; nf = int(TOTAL*fps); a = nf*part//nparts; z = nf*(part + 1)//nparts
    out = f'{OUT}/{os.environ.get("PFX", "part")}{part}.mp4'
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(fps), '-i', '-',
           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    import time; t0 = time.time()
    for fi in range(a, z):
        ctx.save(); ctx.set_source_rgb(0, 0, 0); ctx.paint(); frame(ctx, fi/fps); ctx.restore(); surf.flush(); p.stdin.write(surf.get_data())
        if (fi - a) % 300 == 0: print(part, fi - a, z - a, round(time.time() - t0), flush=True)
    p.stdin.close(); p.wait()

if __name__ == '__main__':
    mode = sys.argv[1]
    print('TOTAL', round(TOTAL, 1))
    if mode == 'stills':
        ts = [float(x) for x in sys.argv[2:]] if len(sys.argv) > 2 else [b['t0'] + 0.8 for b in B]
        os.makedirs(f'{OUT}/st', exist_ok=True)
        for j, tt in enumerate(ts):
            surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf); frame(ctx, tt)
            small = cairo.ImageSurface(cairo.FORMAT_ARGB32, 640, 360); c2 = cairo.Context(small); c2.scale(1/3, 1/3); c2.set_source_surface(surf); c2.paint()
            small.write_to_png(f'{OUT}/st/s{j:03d}.png')
    elif mode == 'audio':
        build_audio(f'{OUT}/{NAME}.wav'); json.dump(meta(), open(f'{OUT}/meta.json', 'w'), indent=1); print(meta())
    elif mode == 'video':
        render_part(int(sys.argv[2]), int(sys.argv[3]))
    elif mode == 'final':
        n = int(sys.argv[2])
        open(f'{OUT}/list.txt', 'w').write(''.join(f"file 'part{k}.mp4'\n" for k in range(n)))
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{OUT}/list.txt', '-i', f'{OUT}/{NAME}.wav',
                        '-c:v', 'libx264', '-preset', 'medium', '-b:v', '1000k', '-maxrate', '1600k', '-bufsize', '3200k', '-pix_fmt', 'yuv420p',
                        '-c:a', 'aac', '-b:a', '128k', '-shortest', '-movflags', '+faststart', f'{OUT}/{NAME}.mp4'], check=True)
