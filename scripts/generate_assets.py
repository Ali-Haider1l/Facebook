#!/usr/bin/env python3
"""Generate the bundled offline visual library for Facebook TV."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps
import random
OUT=Path("assets"); OUT.mkdir(exist_ok=True)
W,H=1600,900
THEMES=[
("TRAVEL",(15,92,135),(55,185,170),"Explore somewhere new"),("SPORTS",(17,42,92),(35,145,220),"The moments that move us"),("FOOD",(104,42,24),(224,132,54),"Good food brings us together"),("NATURE",(14,74,58),(95,170,104),"Find your quiet place"),("MUSIC",(63,30,100),(196,70,145),"Share what you love"),("TECH",(20,47,80),(60,145,190),"Ideas for tomorrow"),("ART",(105,35,55),(226,118,112),"Make something beautiful"),("GAMING",(38,35,92),(110,83,190),"Play together"),("PETS",(92,65,28),(200,155,76),"A little more joy every day"),("COMMUNITY",(22,75,100),(75,150,180),"Better when we're connected"),("FASHION",(80,35,72),(190,105,155),"Your style, your story"),("LEARNING",(26,66,92),(100,155,185),"Curiosity opens doors"),("PHOTOGRAPHY",(30,55,68),(105,140,150),"See the world differently"),("CREATORS",(72,42,100),(160,90,185),"Create. Inspire. Repeat"),("WELLNESS",(25,86,77),(100,175,145),"Make space for yourself"),("NEWS",(45,55,80),(115,135,170),"Stories from around the world"),("SCIENCE",(20,75,105),(80,170,205),"Discover how things work"),("DIY",(100,65,30),(195,145,75),"Make it with your own hands"),("CULTURE",(70,40,85),(165,95,155),"Stories that shape us"),("HISTORY",(65,55,42),(160,135,95),"Explore the past"),("OUTDOORS",(20,90,75),(90,175,115),"Get out and explore"),("DESIGN",(55,65,105),(125,145,205),"Ideas made visible")]
def font(n):
    try:return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",n)
    except OSError:return ImageFont.load_default()
for i,(name,c1,c2,tagline) in enumerate(THEMES):
    random.seed(1800+i)
    grad=Image.linear_gradient("L").resize((W,H)).rotate(random.choice([0,90,180,270]))
    im=ImageOps.colorize(grad,c1,c2).convert("RGB")
    im=Image.blend(im,Image.effect_noise((W,H),30).convert("RGB"),0.19)
    d=ImageDraw.Draw(im,"RGBA")
    for j in range(12):
        x=random.randint(500,1700); y=random.randint(-150,950); r=random.randint(70,330)
        d.ellipse((x-r,y-r,x+r,y+r),fill=(255,255,255,random.randint(8,25)),outline=(255,255,255,35),width=3)
    for j in range(8):
        y=random.randint(80,850); d.arc((480,y-260,1650,y+350),185,350,fill=(255,255,255,random.randint(20,55)),width=random.randint(3,13))
    if name in ("NATURE","TRAVEL"):
        d.polygon([(520,900),(850,300),(1120,900)],fill=(7,24,35,115)); d.polygon([(850,900),(1220,210),(1600,900)],fill=(5,22,36,100)); d.ellipse((1180,120,1370,310),fill=(255,230,170,180))
    elif name in ("SPORTS","GAMING"):
        d.ellipse((1000,230,1460,690),outline=(255,255,255,150),width=18); d.line((1030,460,1430,460),fill=(255,255,255,120),width=10); d.arc((1080,300,1380,620),40,310,fill=(255,255,255,120),width=10)
    else:
        for j in range(7):
            x=random.randint(900,1500); y=random.randint(160,730); r=random.randint(30,130)
            d.rounded_rectangle((x-r,y-r,x+r,y+r),radius=35,outline=(255,255,255,100),width=7)
    d.rounded_rectangle((58,590,1000,842),radius=30,fill=(4,14,28,155),outline=(255,255,255,45),width=2)
    d.text((100,635),name,font=font(30),fill=(175,220,255,255)); d.text((100,695),tagline,font=font(39),fill=(255,255,255,255)); d.text((100,780),"FACEBOOK TV  •  DISCOVER",font=font(18),fill=(215,230,245,230))
    im.save(OUT/("cover-%02d.jpg"%(i+1)),"JPEG",quality=95,optimize=True,progressive=True)
for i,txt in enumerate(["AM","RJ","SK","TN","FA","MK","JD","LS","AR","NK","SM","HA"]):
    random.seed(800+i); base=THEMES[i%len(THEMES)][1]
    grad=Image.linear_gradient("L").resize((640,640)).rotate((i%4)*90)
    im=ImageOps.colorize(grad,base,tuple(min(255,v+65) for v in base)).convert("RGB")
    im=Image.blend(im,Image.effect_noise((640,640),26).convert("RGB"),0.16)
    d=ImageDraw.Draw(im,"RGBA")
    for j in range(10):
        x=random.randint(-100,640); y=random.randint(-100,640); r=random.randint(65,230); d.ellipse((x-r,y-r,x+r,y+r),fill=(255,255,255,random.randint(8,28)))
    d.rounded_rectangle((75,420,565,565),radius=35,fill=(4,15,28,145)); box=d.textbbox((0,0),txt,font=font(86)); d.text(((640-(box[2]-box[0]))/2,445),txt,font=font(86),fill="white")
    im.save(OUT/("profile-%02d.jpg"%(i+1)),"JPEG",quality=93,optimize=True)
files=list(OUT.glob("*.jpg")); total=sum(p.stat().st_size for p in files)
print("Generated",len(files),"offline images:",round(total/1024/1024,2),"MiB")
if total<10*1024*1024: raise SystemExit("Offline image library is below 10 MiB")
