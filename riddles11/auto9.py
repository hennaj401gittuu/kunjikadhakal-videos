def tyre(ctx, x, y, r, rot=0.0, worn=0.0):
    ctx.arc(x, y, r, 0, 2*math.pi); ctx.set_source(radh(x, y, r*0.5, r, [(0, '#3a3a40'), (1, '#121214')])); ctx.fill()
    for k in range(10):
        a = rot + k*math.pi/5
        ctx.move_to(x + r*0.82*math.cos(a), y + r*0.82*math.sin(a)); ctx.line_to(x + r*0.98*math.cos(a + 0.12), y + r*0.98*math.sin(a + 0.12))
        ctx.set_source_rgba(0.5, 0.5, 0.55, 0.5); ctx.set_line_width(r*0.07); ctx.stroke()
    ctx.arc(x, y, r*0.5, 0, 2*math.pi); ctx.set_source(lin(ctx, x - r, y - r, x + r, y + r, [(0, '#e8e8f0'), (1, '#8a8a96')])); ctx.fill()
    ctx.arc(x, y, r*0.16, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#4a4a52')); ctx.fill()

def auto(ctx, x, y, s, t=0.0, roll=0.0, spare_glow=0.0, nums=0.0):
    """side view Kerala auto-rickshaw facing left, wheels on y"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ellipse(ctx, 0, 8, 330, 22); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill()
    # lower body (black) with yellow canopy
    ctx.move_to(-300, -60); ctx.curve_to(-310, -200, -250, -250, -200, -255); ctx.line_to(-170, -255); ctx.line_to(-170, -60); ctx.close_path()
    ctx.set_source(lin(ctx, -310, 0, -170, 0, [(0, '#2a2a2e'), (1, '#121214')])); ctx.fill()                    # front cowl
    ctx.rectangle(-180, -130, 420, 80); ctx.set_source(lin(ctx, 0, -130, 0, -50, [(0, '#2a2a30'), (1, '#0e0e10')])); ctx.fill()
    ctx.move_to(-205, -250); ctx.curve_to(-180, -400, 220, -420, 260, -330); ctx.line_to(270, -130); ctx.line_to(-150, -130); ctx.close_path()
    ctx.set_source(lin(ctx, 0, -420, 0, -130, [(0, '#ffe04a'), (1, '#e0a810')])); ctx.fill()
    ctx.move_to(-150, -330); ctx.line_to(200, -340); ctx.line_to(230, -150); ctx.line_to(-140, -150); ctx.close_path(); ctx.set_source_rgba(0.08, 0.08, 0.1, 0.92); ctx.fill()   # open side
    ctx.rectangle(-60, -330, 14, 190); ctx.set_source_rgba(*hexc('#e0a810')); ctx.fill()
    rrect(ctx, 0, -230, 210, 80, 18); ctx.set_source(lin(ctx, 0, -230, 0, -150, [(0, '#7a4a2a'), (1, '#4a2a14')])); ctx.fill()   # seat
    ctx.move_to(-300, -60); ctx.line_to(-330, -40); ctx.set_source_rgba(0.6, 0.6, 0.62, 1); ctx.set_line_width(8); ctx.stroke()
    ctx.arc(-305, -150, 18, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#fff6c8')); ctx.fill()      # headlight
    ctx.rectangle(-190, -110, 60, 22); ctx.set_source_rgba(*hexc('#ffd23f')); ctx.fill()
    # spare tyre on the back
    tyre(ctx, 300, -190, 70, roll*0.3)
    if spare_glow > 0:
        ctx.arc(300, -190, 92, 0, 2*math.pi); ctx.set_source_rgba(0.3, 1, 0.5, spare_glow); ctx.set_line_width(8); ctx.stroke()
    tyre(ctx, -250, -50, 58, roll); tyre(ctx, 170, -50, 58, roll)
    ctx.restore()
    if nums > 0:
        for k, (px, py) in enumerate(((-250, -50), (170, -50), (170, -50), (300, -190))):
            if k == 2: continue
            marker(ctx, x + px*s, y + py*s - 110*s, {0: 1, 1: 2, 3: 4}[k], nums)
        tagb(ctx, x + 170*s, y + 60, 'മറുവശത്ത് 3', nums, '#ffffff', size=28)

