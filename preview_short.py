"""Contact sheet for a Short: python3 preview_short.py [time] in the run folder -> sheet.png (white band = caption area)."""
import sys, os, cairo
T = float(sys.argv[1]) if len(sys.argv) > 1 else 2.0; sys.argv = ['x', 'none']
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'render_doodle.py')).read().split("if __name__")[0])
cw, ch, cols = 300, 533, 5; R = (len(S) + cols - 1) // cols
O = cairo.ImageSurface(cairo.FORMAT_RGB24, cw * cols, ch * R); oc = cairo.Context(O)
for i, (sc, p, t) in enumerate(S):
    ob = make(sc, p, 4, i); s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ob.frame(cairo.Context(s), T)
    x, y = i % cols * cw, i // cols * ch; oc.save(); oc.translate(x, y); oc.scale(cw / W, ch / H); oc.set_source_surface(s); oc.get_source().set_filter(cairo.FILTER_GOOD); oc.paint(); oc.restore()
    oc.set_source_rgba(1, 1, 1, .6); oc.rectangle(x + 60, y + ch * .64, 180, ch * .05); oc.fill(); oc.set_source_rgb(1, 1, 0); oc.set_font_size(26); oc.move_to(x + 6, y + 26); oc.show_text(str(i))
O.write_to_png('sheet.png')
