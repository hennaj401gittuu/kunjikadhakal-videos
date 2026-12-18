import sys, cairo
sys.argv = ['rv11', 'none']
src = open('/home/claude/riddles11/rv11.py').read().split("if __name__ == '__main__':")[0]
g = {}; exec(compile(src, 'rv11', 'exec'), g)
B = g['B']; ids = [int(x) for x in sys.argv_ids] if False else None
from PIL import Image
want = [int(a) for a in open('/tmp/claude-0/ids.txt').read().split()]
ims = []
for i in want:
    b = B[i]
    for tt in (b['t0'] + 0.8, b['end'] - 0.3):
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s); g['frame'](c, tt); s.write_to_png('/tmp/claude-0/x.png')
        ims.append(Image.open('/tmp/claude-0/x.png').convert('RGB').resize((640, 360)))
sh = Image.new('RGB', (3*640, ((len(ims)+2)//3)*360))
for k, im in enumerate(ims): sh.paste(im, ((k % 3)*640, (k//3)*360))
sh.save('/tmp/claude-0/snap.png'); print(g['TOTAL'])
