import glob,os
from PIL import Image,ImageFilter,ImageEnhance
os.makedirs("../assets/img",exist_ok=True)
for f in sorted(glob.glob("../assets/raw/*.jpg")):
    n=os.path.basename(f)[:-4]; o=f"../assets/img/{n}.jpg"; ob=f"../assets/img/{n}_bg.jpg"
    if os.path.exists(o) and os.path.exists(ob): continue
    im=Image.open(f).convert("RGB")
    if max(im.size)>2400: im.thumbnail((2400,2400))
    im.save(o,quality=90)
    b=im.copy(); b.thumbnail((640,640)); 
    w,h=b.size; s=max(480/w,270/h); b=b.resize((int(w*s)+1,int(h*s)+1))
    b=b.filter(ImageFilter.GaussianBlur(14)); b=ImageEnhance.Brightness(b).enhance(0.5)
    b.save(ob,quality=85)
print("done",len(glob.glob("../assets/img/*_bg.jpg")))
