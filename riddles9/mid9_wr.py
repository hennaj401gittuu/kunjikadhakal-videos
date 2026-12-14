# ------------------------------------------------------------------ wrong cards
def red(ctx):
    card(ctx, 'card_red'); ftext(ctx, 'എന്തുകൊണ്ട് പലരും തെറ്റിക്കുന്നു?', W/2, 160, 62, '#ff8a7a')

def wrong_lines(lines, xm=None):
    def d(c, lt_):
        red(c)
        for k, (s, col, at) in enumerate(lines):
            tagb(c, W/2, 340 + k*170, s, prog(lt_, at, 0.3), col, size=54)
        if xm: xmark(c, xm, 340, 46, prog(lt_, 1.2, 0.3))
    return d

def q_overlay(ctx, lines, lt_):
    for k, (s, col) in enumerate(lines):
        tagb(ctx, W/2, 340 + k*110, s, prog(lt_, 0.3 + 0.35*k, 0.3), col, size=50)

def dimq(c): c.set_source_rgba(0, 0, 0, 0.58); c.paint()

