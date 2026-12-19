"""one still for every planned shot (middle of the shot) -> out/sh/*.png"""
import sys,os
sys.argv=['x','none']; exec(open('/home/claude/det12/ep12.py').read().split("if __name__ == '__main__':")[0])
os.makedirs(OUT+'/sh',exist_ok=True)
import glob
[os.remove(f) for f in glob.glob(OUT+'/sh/*')]
only=set(os.environ.get('ONLY','').split()) ; k=0
for b in B:
    for (nm,a,z,ns) in plan(b):
        if only and nm not in only: k+=1; continue
        tt=a+(z-a)*(0.75 if z-a<6 else 0.85)
        if b.get('timer'): tt=b['tt0']+1.2
        s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s); frame(c,tt)
        m=cairo.ImageSurface(cairo.FORMAT_ARGB32,960,540); c2=cairo.Context(m); c2.scale(.5,.5); c2.set_source_surface(s); c2.paint(); m.write_to_png(f'{OUT}/sh/{k:03d}_{nm}.png'); k+=1
print(k)
