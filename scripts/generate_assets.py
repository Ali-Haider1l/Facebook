#!/usr/bin/env python3
"""Create a useful offline visual library for the Facebook TV interface.

The artwork is generated locally (no remote image dependencies). The large
landscape covers are used by the Discover/Watch cards; portrait tiles are used
for people/community previews. A size check prevents shipping a tiny asset pack.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math, random

OUT = Path("assets")
OUT.mkdir(exist_ok=True)
W, H = 1600, 900
THEMES = [
    ("TRAVEL", (15, 92, 135), (55, 185, 170), "Explore somewhere new"),
    ("SPORTS", (17, 42, 92), (35, 145, 220), "The moments that move us"),
    ("FOOD", (104, 42, 24), (224, 132, 54), "Good food brings us together"),
    ("NATURE", (14, 74, 58), (95, 170, 104), "Find your quiet place"),
    ("MUSIC", (63, 30, 100), (196, 70, 145), "Share what you love"),
    ("TECH", (20, 47, 80), (60, 145, 190), "Ideas for tomorrow"),
    ("ART", (105, 35, 55), (226, 118, 112), "Make something beautiful"),
    ("GAMING", (38, 35, 92), (110, 83, 190), "Play together"),
    ("PETS", (92, 65, 28), (200, 155, 76), "A little more joy every day"),
    ("COMMUNITY", (22, 75, 100), (75, 150, 180), "Better when we're connected"),
    ("FASHION", (80, 35, 72), (190, 105, 155), "Your style, your story"),
    ("LEARNING", (26, 66, 92), (100, 155, 185), "Curiosity opens doors"),
    ("PHOTOGRAPHY", (30, 55, 68), (105, 140, 150), "See the world differently"),
    ("CREATORS", (72, 42, 100), (160, 90, 185), "Create. Inspire. Repeat"),
    ("WELLNESS", (25, 86, 77), (100, 175, 145), "Make space for yourself"),
    ("NEWS", (45, 55, 80), (115, 135, 170), "Stories from around the world"),
]
def font(size, bold=True):
    candidates = ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]
    for p in candidates:
        try: return ImageFont.truetype(p, size)
        except OSError: pass
    return ImageFont.load_default()

for i, (name, c1, c2, tagline) in enumerate(THEMES):
    random.seed(1800 + i)
    im = Image.new("RGB", (W,H))
    px = im.load()
    # Smooth diagonal colour field, then a subtle fine-grain finish.
    for y in range(H):
        for x in range(W):
            t = min(1, max(0, (x/W*.62 + y/H*.38)))
            wave = 0.035 * math.sin((x+y+i*31)/47)
            t = min(1, max(0, t+wave))
            px[x,y] = tuple(int(c1[k]*(1-t)+c2[k]*t) for k in range(3))
    d = ImageDraw.Draw(im, "RGBA")
    # Large layered circles and flowing ribbons give each card a distinct poster.
    for j in range(9):
        r = random.randint(90, 340)
        x = random.randint(500, 1700); y = random.randint(-150, 950)
        d.ellipse((x-r,y-r,x+r,y+r), fill=(255,255,255,random.randint(8,24)), outline=(255,255,255,35), width=3)
    for j in range(7):
        y = random.randint(80,850)
        d.arc((480,y-260,1650,y+350), 185, 350, fill=(255,255,255,random.randint(18,48)), width=random.randint(3,13))
    # A foreground silhouette/shape motif varies by subject.
    if name in ("NATURE","TRAVEL"):
        d.polygon([(520,900),(850,300),(1120,900)], fill=(7,24,35,105))
        d.polygon([(850,900),(1220,210),(1600,900)], fill=(5,22,36,90))
        d.ellipse((1180,120,1370,310), fill=(255,230,170,170))
    elif name in ("SPORTS","GAMING"):
        d.ellipse((1000,230,1460,690), outline=(255,255,255,150), width=18)
        d.line((1030,460,1430,460), fill=(255,255,255,120), width=10)
        d.arc((1080,300,1380,620), 40, 310, fill=(255,255,255,120), width=10)
    elif name in ("FOOD","PETS"):
        d.ellipse((1030,250,1510,730), fill=(255,255,255,24), outline=(255,255,255,110), width=12)
        for j in range(12):
            x=random.randint(1080,1460); y=random.randint(300,680); r=random.randint(12,35)
            d.ellipse((x-r,y-r,x+r,y+r),fill=(255,255,255,random.randint(70,160)))
    else:
        for j in range(6):
            x=random.randint(850,1450); y=random.randint(170,730); r=random.randint(35,130)
            d.rounded_rectangle((x-r,y-r,x+r,y+r),radius=35,outline=(255,255,255,95),width=7)
    # Contrast panel for readable labels.
    d.rounded_rectangle((58,590,920,842), radius=30, fill=(4,14,28,130), outline=(255,255,255,38), width=2)
    d.text((100,640), name, font=font(30), fill=(175,220,255,255))
    d.text((100,700), tagline, font=font(39), fill=(255,255,255,255))
    d.text((100,780), "FACEBOOK TV  •  DISCOVER", font=font(18), fill=(215,230,245,220))
    # Add restrained texture so offline covers retain visual depth on large TVs.
    noise = Image.effect_noise((W,H), 13).convert("L")
    overlay = Image.new("RGB",(W,H),(255,255,255))
    im = Image.composite(overlay, im, noise.point(lambda p: int(p*0.10)))
    im.save(OUT / ("cover-%02d.jpg" % (i+1)), "JPEG", quality=91, optimize=True, progressive=True)

# Local square profile/community tiles with distinct colour palettes and initials.
initials = ["AM","RJ","SK","TN","FA","MK","JD","LS","AR","NK","SM","HA"]
for i, initials_text in enumerate(initials):
    random.seed(800+i)
    base = THEMES[i % len(THEMES)][1]
    im = Image.new("RGB",(640,640),base)
    d=ImageDraw.Draw(im,"RGBA")
    for j in range(12):
        x=random.randint(-100,640); y=random.randint(-100,640); r=random.randint(70,260)
        d.ellipse((x-r,y-r,x+r,y+r),fill=(255,255,255,random.randint(8,25)))
    d.ellipse((170,90,470,390),fill=(255,255,255,32),outline=(255,255,255,110),width=8)
    d.rounded_rectangle((75,420,565,565),radius=35,fill=(4,15,28,125))
    box=d.textbbox((0,0),initials_text,font=font(86))
    d.text(((640-(box[2]-box[0]))/2,445),initials_text,font=font(86),fill="white")
    im.save(OUT / ("profile-%02d.jpg" % (i+1)),"JPEG",quality=90,optimize=True)

files = list(OUT.glob("*.jpg"))
total = sum(p.stat().st_size for p in files)
print("Generated", len(files), "offline visual assets:", round(total/1024/1024,2), "MiB")
if total < 10 * 1024 * 1024:
    raise SystemExit("Asset library is below the required 10 MiB minimum")
