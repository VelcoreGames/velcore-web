import sys,glob
from PIL import Image
k=sys.argv[1:]; fs=[f for f in sorted(glob.glob('out/*.jpg')) if any(x in f for x in k)]
W=760;c=2 if len(fs)<=4 else 3;r=-(-len(fs)//c)
s=Image.new('RGB',(W*c+10*(c+1),W*r+10*(r+1)),'#888')
for i,f in enumerate(fs): s.paste(Image.open(f).resize((W,W),Image.LANCZOS),(10+(i%c)*(W+10),10+(i//c)*(W+10)))
s.save('hoja.png')
