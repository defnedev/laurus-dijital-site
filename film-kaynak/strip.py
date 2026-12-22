import sys; from PIL import Image; import numpy as np
d,out=sys.argv[1:3]; rows=[r.split(':') for r in sys.argv[3:]]  # start:x:y
W=Image.new('RGB',(6*320,300*len(rows)))
for j,(s,x,y) in enumerate(rows):
    for i in range(6): a=Image.open(f'{d}/{int(s)+i:04d}.png'); W.paste(a.crop((int(x),int(y),int(x)+318,int(y)+298)),(i*320,j*300))
W.save(out)
