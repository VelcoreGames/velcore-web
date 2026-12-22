import sys,glob
from PIL import Image
fs=sorted(glob.glob('/tmp/st/*.jpg')); W,H=405,720; c=6; r=(len(fs)+c-1)//c
s=Image.new('RGB',(c*W,r*H))
for i,f in enumerate(fs): s.paste(Image.open(f).resize((W,H)),((i%c)*W,(i//c)*H))
s.save(sys.argv[1],quality=88)
