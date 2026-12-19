import sys, cairo, math
sys.argv = ['x', 'none']; sys.path.insert(0, '/home/claude/det12')
exec(open('/home/claude/det12/ep12.py').read().split("if __name__ == '__main__':")[0])
import mltext
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
c.save(); c.translate(W/2, 700); c.scale(1.45, 1.45); c.translate(-930, -640)
bgs.paint(c, 'hall12'); gframe(c, 560, 470, 200, 250, 'temple', 0.3); gframe(c, CENTER[0], CENTER[1], 340, 420, 'nila', 0.3, cut=True); window_live(c, 0.3, True)
glow(c, 860, 470, 300, (1, 0.85, 0.4), 0.35)
human(c, 1210, F + 110, SI*1.25, ALEX, dict(face=-1, expr='smug', arm_l='hip', arm_r='down'), 0.6)
human(c, 450, F + 110, SI*1.25, VARMA, dict(face=1, expr='shock', arm_l='up', arm_r='up'), 0.6)
human(c, 640, F + 130, SI*1.25, ARJUN, dict(face=1, expr='shock', arm_l='hip', arm_r='point'), 0.6)
text(c, '?', 960, 560, 200, '#ffd23f')
c.restore()
c.rectangle(0, 0, W, 300); c.set_source_rgba(0, 0, 0, 1); c.fill()
mltext.draw(c, 'ആരാണ് *രാജകീയ ചിത്രം* മോഷ്ടിച്ചത്?', W/2, 150, 150, color=(1, 1, 1), stroke=None, hi=(1, 0.82, 0.25), max_w=1800, max_lines=1)
s.write_to_png(OUT + '/thumb_full.png')
from PIL import Image
im = Image.open(OUT + '/thumb_full.png').convert('RGB').resize((1280, 720), Image.LANCZOS); im.save(OUT + '/KP_Who_Stole_the_Royal_Painting_thumb.jpg', quality=92); im.resize((320, 180), Image.LANCZOS).save(OUT + '/thumb_small.png')
