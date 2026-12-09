import sys, cairo, math
sys.argv = ['x', 'none']
sys.path.insert(0, '/home/claude/det7')
exec(open('/home/claude/det7/ep7.py').read().split("if __name__ == '__main__':")[0])
import mltext
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
c.save(); c.translate(W/2, H/2 + 150); c.scale(1.25, 1.25); c.translate(-900, -700)
bgs.paint(c, 'shop7')
bars(c, *WIN, missing=True)
puddle(c, 300, F + 40, 1.2); jug(c, 190, F + 30, 0.5, fallen=True)
coil(c, COIL[0], COIL[1], 0.55, 0.5, False, True, 0.3)
drawer(c, 'broken', 0.3)
glow(c, 1000, 760, 600, (1, 0.9, 0.6), 0.22)
human(c, 1520, F, 0.62, HAMSA, dict(face=-1, expr='shock', arm_l='up', arm_r='up'), 0.3)
human(c, 1120, F, 0.64, SHAMEER, dict(face=-1, expr='scared', arm_r='hold', hold_prop='phone'), 0.3)
human(c, 620, F, 0.7, ARJUN, dict(face=1, expr='smug', arm_r='point', arm_l='hip'), 0.3)
lotto_ticket(c, 900, 560, 0.42, -0.15, hl=True)
c.restore()
c.rectangle(0, 0, W, 300); c.set_source_rgba(0, 0, 0, 1); c.fill()
mltext.draw(c, 'ആരാണ് ലോട്ടറി ടിക്കറ്റ് *മോഷ്ടിച്ചത്?*', W/2, 150, 120, color=(1, 1, 1), stroke=None, hi=(1, 0.82, 0.25), max_w=1200, max_lines=2)
s.write_to_png('/home/claude/det7/out/thumb_full.png')
from PIL import Image
im = Image.open('/home/claude/det7/out/thumb_full.png').convert('RGB'); im.save('/home/claude/det7/out/KP_Who_Stole_the_Lottery_Ticket_thumb.jpg', quality=90)
im.resize((320, 180)).save('/home/claude/det7/out/thumb_small.png')
