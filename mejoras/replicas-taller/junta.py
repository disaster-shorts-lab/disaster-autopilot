import sys,os
from PIL import Image
for n in sys.argv[1:]:
    f=f'/tmp/pv{n}/sheet.jpg'
    if not os.path.exists(f): print('falta',n); continue
    im=Image.open(f).convert('RGB'); w,h=im.size; R=[im.crop((0,r*550,w,min(h,r*550+500))) for r in range((h+549)//550)]
    out=Image.new('RGB',(2*w,500*((len(R)+1)//2)))
    for i,r in enumerate(R): out.paste(r,((i%2)*w,(i//2)*500))
    out.resize((int(out.width*.75),int(out.height*.75))).save(f'/tmp/v{n}.jpg',quality=80)
