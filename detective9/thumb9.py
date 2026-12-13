import sys, cairo, math
sys.argv = ['x', 'none']
sys.path.insert(0, '/home/claude/det9')
exec(open('/home/claude/det9/ep9.py').read().split("if __name__ == '__main__':")[0])
import mltext
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
class _B(dict): pass
bb = dict(spk='N', t0=-10, t1=-9, env=[])
c.save(); c.translate(W/2, H/2 + 200); c.scale(1.25, 1.25); c.translate(-1060, -640)
bgs.paint(c, 'shop9')
case9(c, 'fake', 1.0, 0.3)
kannadi(c, MIR[0], MIR[1] - 20, 0.62, lamps=2, glow_=0.7)
human(c, 1560, F, SI, IBRAHIM, dict(face=-1, expr='shock', arm_l='up', arm_r='up'), 0.3)
human(c, 920, F, SI, JOSEPH, dict(face=1, expr='scared', arm_r='up'), 0.3)
human(c, 600, F, SI*1.05, ARJUN, dict(face=1, expr='smug', arm_r='point', arm_l='hip'), 0.3)
c.restore()
c.rectangle(0, 0, W, 300); c.set_source_rgba(0, 0, 0, 1); c.fill()
mltext.draw(c, 'ആരാണ് ആറന്മുള കണ്ണാടി *മോഷ്ടിച്ചത്?*', W/2, 150, 120, color=(1, 1, 1), stroke=None, hi=(1, 0.82, 0.25), max_w=1200, max_lines=2)
s.write_to_png('/home/claude/det9/out/thumb_full.png')
from PIL import Image
im = Image.open('/home/claude/det9/out/thumb_full.png').convert('RGB'); im.save('/home/claude/det9/out/KP_Who_Stole_the_Aranmula_Kannadi_thumb.jpg', quality=90)
im.resize((320, 180)).save('/home/claude/det9/out/thumb_small.png')
