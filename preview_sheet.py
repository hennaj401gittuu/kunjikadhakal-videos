import sys,cairo; sys.argv=['x','none']+sys.argv[1:]
src=open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'render_doodle.py')).read().split("if __name__")[0]
exec(src)
a,b=int(sys.argv[2]),int(sys.argv[3]); idx=[i for i in range(a,min(b,len(S)))]
cw,ch,cols=480,270,4; R=(len(idx)+cols-1)//cols
O=cairo.ImageSurface(cairo.FORMAT_RGB24,cw*cols,(ch+20)*R); oc=cairo.Context(O); oc.set_source_rgb(1,1,1); oc.paint()
for j,i in enumerate(idx):
    sc,p,t=S[i]; ob=make(sc,p,4,i); s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s); ob.frame(c,2.0)
    x,y=j%cols*cw,j//cols*(ch+20); oc.save(); oc.translate(x,y); oc.scale(cw/W,ch/H); oc.set_source_surface(s); oc.get_source().set_filter(cairo.FILTER_GOOD); oc.paint()
    oc.restore(); oc.set_source_rgba(1,1,1,.55); oc.rectangle(x+120,y+ch*.79,240,ch*.065); oc.fill()
    oc.set_source_rgb(0,0,0); oc.set_font_size(11); oc.move_to(x+2,y+ch+14); oc.show_text(f"{i} {t[:80]}")
O.write_to_png(f'sheet_{a}.png')
