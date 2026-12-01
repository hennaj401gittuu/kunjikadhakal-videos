import sys; names=sys.argv[1:]; sys.argv=['x','n']
sys.path.insert(0,'/home/claude/det3')
import ep3, cairo
from PIL import Image
ims=[]
for nm in names:
    for b in ep3.B:
        pl=ep3.plan(b); hit=[p for p in pl if p[0]==nm]
        if hit:
            a,z=hit[0][1],hit[0][2]; tt=a+(z-a)*0.8
            s=cairo.ImageSurface(cairo.FORMAT_ARGB32,1920,1080); c=cairo.Context(s); ep3.frame(c,tt); s.write_to_png('/tmp/x.png')
            ims.append(Image.open('/tmp/x.png').convert('RGB').resize((640,360))); break
sh=Image.new('RGB',(640*3,360*((len(ims)+2)//3)))
for i,im in enumerate(ims): sh.paste(im,((i%3)*640,(i//3)*360))
sh.save('/home/claude/det3/fix.jpg',quality=80)
