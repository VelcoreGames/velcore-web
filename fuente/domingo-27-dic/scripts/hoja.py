import sys,glob
from PIL import Image,ImageDraw,ImageFont
i=sys.argv[1]; fs=sorted(glob.glob(f'/tmp/st-{i}/*.jpg')); W,H=Image.open(fs[0]).size; H2=int(H*.80); c=min(9,len(fs)) if len(fs)>14 else min(5,len(fs)); r=-(-len(fs)//c)
s=Image.new('RGB',(c*(W+4),r*(H2+4)),'#777'); d=ImageDraw.Draw(s); f=ImageFont.truetype('/home/claude/v3/public/Roboto.ttf',20)
for k,p in enumerate(fs):
    x,y=(k%c)*(W+4),(k//c)*(H2+4); s.paste(Image.open(p).crop((0,int(H*.08),W,int(H*.08)+H2)),(x,y)); d.text((x+6,y+4),p[-10:-4].lstrip('0'),font=f,fill='#fff')
s.save(f'/tmp/hoja-{i}.png'); print(s.size,len(fs))
