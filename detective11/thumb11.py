import sys, cairo, math
sys.argv = ['x', 'none']; sys.path.insert(0, '/home/claude/det11')
exec(open('/home/claude/det11/ep11.py').read().split("if __name__ == '__main__':")[0])
import mltext
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
c.save(); c.translate(W/2, 690); c.scale(1.42, 1.42); c.translate(-960, -640)
bgs.paint(c, 'cab11'); win_live(c, 0.4); cab_table(c)
glow(c, 1110, 620, 330, (1, 0.85, 0.4), 0.7); idol_box(c, 1110, 745, 1.12, True, 0.75)
human(c, 1500, F + 90, SI*1.28, VIKRAM, dict(face=-1, expr='smug', arm_l='hip', arm_r='down'), 0.6)
human(c, 440, F + 90, SI*1.28, SALEEM, dict(face=1, expr='scared', arm_l='up', arm_r='up'), 0.6)
human(c, 790, F + 110, SI*1.28, ARJUN, dict(face=1, expr='think', arm_l='notebook', arm_r='write'), 0.6)
cup(c, 1260, 752, 0.62, 1.0, False, 0.4, False)
c.restore()
c.rectangle(0, 0, W, 300); c.set_source_rgba(0, 0, 0, 1); c.fill()
mltext.draw(c, 'ആരാണ് *സ്വർണ്ണ വിഗ്രഹം* മോഷ്ടിച്ചത്?', W/2, 150, 150, color=(1, 1, 1), stroke=None, hi=(1, 0.82, 0.25), max_w=1780, max_lines=1)
s.write_to_png(OUT + '/thumb_full.png')
from PIL import Image
im = Image.open(OUT + '/thumb_full.png').convert('RGB').resize((1280, 720), Image.LANCZOS); im.save(OUT + '/KP_Who_Stole_the_Golden_Idol_thumb.jpg', quality=92); im.resize((320, 180), Image.LANCZOS).save(OUT + '/thumb_small.png')
