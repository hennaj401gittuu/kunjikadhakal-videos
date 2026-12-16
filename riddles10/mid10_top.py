# ====================================================================== Hard Malayalam Riddles #10 (worlds, props, cards, shots) — ALL on-screen text Malayalam
import rbgs2, rbgs3, rbgs4
from rbgs4 import BR_Y
from chars import SHIBU, THOMAS, SAJEEV, VINOD, FAIZAL, KUNJAMMA, SARASWATHI, KUNJAPPAN, BABU
import mlpatch

def ftext(ctx, s, x, y, size, col='#ffffff', alpha=1.0, outline_=True, align='c', maxw=1800):
    """outlined Malayalam text (Manjari via mltext); y = baseline"""
    w = text_w(ctx, s, size)
    if w > maxw: size *= maxw/w
    return mlpatch.text(ctx, s, x, y, size, col, align=align, alpha=alpha, stroke=(0.03, 0.03, 0.08) if outline_ else None)

def poses_for2(b, who):
    if who in ('A', 'M'): return poses_for(b, who)
    sp = b['spk']
    return dict(expr='smile' if sp == who else 'neutral', arm_r='point' if sp == who else 'down', arm_l='hip')

def P_(ctx, b, t, who, spec, x, y, s, face, **kw):
    po = poses_for2(b, who); po['face'] = face; po['talk'] = talk_of(b, who, t); po.update(kw)
    human(ctx, x, y, s, spec, po, t)

def meenu(ctx, b, t, x, y, s, face=1, expr=None, **kw):
    pm = poses_for(b, 'M'); pm['face'] = face; pm['talk'] = talk_of(b, 'M', t)
    if expr and b['spk'] == 'M': pm['expr'] = expr
    pm.update(kw); human(ctx, x, y, s, MEENU, pm, t)

def board(ctx, x, y, w, h, s, bg='#8a2a1a', fg='#fff4d8', size=56):
    rrect(ctx, x - w/2, y - h/2, w, h, 14); ctx.set_source(lin(ctx, 0, y - h/2, 0, y + h/2, [(0, bg), (1, dk(bg, 0.35))])); ctx.fill()
    rrect(ctx, x - w/2 + 10, y - h/2 + 10, w - 20, h - 20, 10); ctx.set_source_rgba(0.95, 0.85, 0.6, 1); ctx.set_line_width(4); ctx.stroke()
    ftext(ctx, s, x, y + size*0.36, size, fg, outline_=False, maxw=w - 40)

# ------------------------------------------------------------------ studio / title / end cards (Malayalam)
def studio_world(ctx, t, b, lt_=0.0):
    rbgs.paint(ctx, 'studio')
    ftext(ctx, 'കടങ്കഥ സമയം', 980, 262, 62, '#f6f2e0', outline_=False)
    ftext(ctx, '6 കടുകട്ടി കടങ്കഥകൾ', 980, 350, 46, '#ffd23f', outline_=False)
    for k, (x, y, s) in ST.items():
        po = poses_for(b, k); po['face'] = 1 if k == 'A' else -1; po['talk'] = talk_of(b, k, t)
        human(ctx, x, y, s, ARJUN if k == 'A' else MEENU, po, t)

def title_card(ctx, t, lt_):
    rbgs.paint(ctx, 'studio'); ctx.set_source_rgba(0.02, 0.02, 0.06, 0.55); ctx.paint()
    human(ctx, 380, 1080, 0.85, ARJUN, dict(face=1, arm_l='chin', expr='smug'), t)
    human(ctx, 1560, 1080, 0.85, MEENU, dict(face=-1, arm_l='chips', arm_r='eat', expr='smile'), t)
    s = 1 + 0.03*sprog(lt_, 0, 4)
    ctx.save(); ctx.translate(W/2, 380); ctx.scale(s, s)
    ftext(ctx, 'കടുകട്ടി കടങ്കഥകൾ', 0, 0, 120, '#ffffff', alpha=prog(lt_, 0.1, 0.3), maxw=1100)
    ftext(ctx, '#10', 0, 190, 170, '#ffd23f', alpha=prog(lt_, 0.4, 0.3)); ctx.restore()
    tagb(ctx, W/2, 780, '6% പേർക്ക് മാത്രം', prog(lt_, 1.0, 0.4), '#1a1a1a', bg='#ffd23f', size=58)

def score_card(ctx, t, lt_):
    rbgs.paint(ctx, 'studio'); ctx.set_source_rgba(0.02, 0.02, 0.06, 0.6); ctx.paint()
    ftext(ctx, 'എത്രയെണ്ണം ശരിയായി?', W/2, 230, 88, '#ffffff', alpha=prog(lt_, 0.1, 0.3))
    for k in range(6):
        x = W/2 - 5*120 + k*240; p = prog(lt_, 0.6 + k*0.25, 0.3)
        ctx.arc(x, 470, 80, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#2a6ae8', p)); ctx.fill()
        text(ctx, str(k + 1), x, 495, 76, '#ffffff', alpha=p)
    tagb(ctx, W/2, 700, 'സ്കോർ കമന്റ് ചെയ്യൂ: _ / 6', prog(lt_, 2.4, 0.3), '#1a1a1a', bg='#ffd23f', size=58)
    rrect(ctx, 460, 830, 1000, 150, 26); ctx.set_source_rgba(1, 1, 1, 0.95*prog(lt_, 3.0, 0.3)); ctx.fill()
    if lt_ > 3.0:
        text(ctx, 'കമന്റ് ചേർക്കൂ...', 520, 885, 34, '#10a9a9a', align='l')
        parts = ['', '5/6', '5/6 കിട്ടി!']; n = int(clamp((lt_ - 3.3)/1.2)*2.999)
        if parts[n]: text(ctx, parts[n], 520, 955, 56, '#222222', align='l')

def sub_card(ctx, t, lt_):
    rbgs.paint(ctx, 'studio'); ctx.set_source_rgba(0.02, 0.02, 0.06, 0.55); ctx.paint()
    human(ctx, 420, 1080, 0.85, ARJUN, dict(face=1, arm_r='wave', expr='smile'), t)
    human(ctx, 1500, 1080, 0.85, MEENU, dict(face=-1, arm_l='chips', arm_r='wave', expr='laugh'), t)
    ftext(ctx, 'കൂടുതൽ കടങ്കഥകൾക്ക് സബ്സ്ക്രൈബ് ചെയ്യൂ!', W/2, 260, 70, '#ffffff', alpha=prog(lt_, 0.1, 0.3), maxw=1500)
    pp = 1 + 0.06*math.sin(t*7); sub = lt_ > 2.4
    ctx.save(); ctx.translate(W/2, 520); ctx.scale(pp, pp)
    rrect(ctx, -280, -80, 560, 160, 80); ctx.set_source_rgba(*hexc('#555555' if sub else '#e62117')); ctx.fill()
    ctx.select_font_face('Poppins ExtraBold', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(64)
    s_ = 'Subscribed' if sub else 'Subscribe'; e = ctx.text_extents(s_)
    ctx.move_to(-e.width/2 - e.x_bearing, 24); ctx.set_source_rgba(1, 1, 1, 1); ctx.show_text(s_); ctx.new_path(); ctx.restore()
    p = prog(lt_, 1.6, 0.5)
    if p > 0:
        yy = lerp(800, 560, sprog(lt_, 1.6, 0.6)) + 20*prog(lt_, 2.3, 0.15)
        ctx.arc(W/2 + 150, yy, 46, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#f3c39a')); ctx.fill()
    ftext(ctx, 'എല്ലാ ദിവസവും പുതിയ രഹസ്യങ്ങൾ', W/2, 770, 52, '#ffd23f', alpha=prog(lt_, 1.0, 0.3))

