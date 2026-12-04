import numpy as np, subprocess, os, glob, shutil
from PIL import Image, ImageDraw, ImageFont, ImageFilter
os.chdir("/home/claude/heist-frames/oakland"); os.makedirs("v3", exist_ok=True)
W, H = 1080, 1920
FB = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
RED = (255, 59, 59)
yy, xx = np.mgrid[0:H, 0:W]; r = np.sqrt(((xx - W/2)/(W*0.75))**2 + ((yy - H/2)/(H*0.7))**2)
VIG = np.clip(1.15 - r*0.75, 0.35, 1)[..., None]
def fit(im):
    im = im.convert("RGB"); s = max(W/im.width, H/im.height)
    im = im.resize((round(im.width*s), round(im.height*s)), Image.LANCZOS)
    l, t = (im.width-W)//2, (im.height-H)//2; return im.crop((l, t, l+W, t+H))
def grade(im, seed=0):
    a = np.asarray(fit(im)).astype(np.float32)/255
    g = a.mean(2, keepdims=True); a = g + (a-g)*0.72            # desaturate
    a = np.clip((a-0.5)*1.12+0.5, 0, 1)                           # contrast
    lum = a.mean(2, keepdims=True)
    a = a*(1-0.22*(1-lum)) + np.array([0.30, 0.16, 0.42])*0.22*(1-lum)   # purple shadows
    a = a*(1-0.10*lum) + np.array([0.70, 0.95, 1.0])*0.10*lum            # cool highlights
    a = a*VIG
    a += np.random.default_rng(seed).normal(0, 0.025, (H, W, 1))         # film grain
    return Image.fromarray((np.clip(a, 0, 1)*255).astype(np.uint8))
def overlay(lines):
    o = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(o)
    for y in range(560): d.line([(0, y), (W, y)], fill=(8, 4, 16, int(200*(1-y/560)**1.4)))
    y = 150
    for txt, col, size in lines:
        f = ImageFont.truetype(FB, size)
        while d.textlength(txt, font=f) > W-120: size -= 4; f = ImageFont.truetype(FB, size)
        d.text((W//2, y), txt, font=f, fill=col, anchor="mt", stroke_width=4, stroke_fill=(10, 5, 20))
        y += int(size*1.15)
    d.rectangle([W//2-60, y+18, W//2+60, y+26], fill=RED)
    return o
def label(tag): return (tag, (150, 220, 230), 44)
W_ = (255,255,255)
def crop(src, fx0, fy0, fx1, fy1):
    im = Image.open(src); w, h = im.size; return im.crop((int(w*fx0), int(h*fy0), int(w*fx1), int(h*fy1)))
SHOTS = [
 ("v/louvre.mp4", [label("BREAKING"), ("4 DAYS BEFORE", W_, 105), ("THE LOUVRE HEIST", RED, 95)]),
 ("empty.jpg", [label("ANOTHER MUSEUM WAS HIT"), ("THE LOOT IS", W_, 110), ("STILL MISSING", RED, 110)]),
 ("door.jpg", [label("OAKLAND, CALIFORNIA"), ("3:30 AM", RED, 140), ("BREAK-IN", W_, 110)]),
 ("ransack.jpg", [label("THE HAUL"), ("1,000+", RED, 150), ("ITEMS GONE", W_, 110)]),
 ("baskets.jpg", [label("WHAT THEY TOOK"), ("NATIVE AMERICAN", W_, 90), ("BASKETS", RED, 120)]),
 ("pins.jpg", [label("WHAT THEY TOOK"), ("JEWELRY, PINS", W_, 100), ("& TROPHIES", RED, 110)]),
 ("v/cctv.mp4", [label("AI RECREATION"), ("2 MASKED", W_, 115), ("FIGURES", RED, 115)]),
 ("board.jpg", [label("THE INVESTIGATION"), ("THE FBI", W_, 120), ("JOINS THE HUNT", RED, 100)]),
 ("cuffs.jpg", [label("ANNOUNCED THIS WEEK"), ("2 ARRESTED", RED, 125), ("JUNE & NOVEMBER", W_, 85)]),
 (crop("board.jpg", .15, .2, .85, .8), [label("BUT"), ("NO CHARGES", RED, 120), ("3RD PERSON WANTED", W_, 80)]),
 (crop("empty.jpg", .2, .25, .8, .85), [label("THE RESULT"), ("0 ITEMS", RED, 140), ("RECOVERED", W_, 110)]),
 (crop("ransack.jpg", .1, .35, .9, .95), [("WHERE DID", W_, 125), ("IT ALL GO?", RED, 125)]),
]
for i, (src, lines) in enumerate(SHOTS, 1):
    ov = overlay(lines); out = f"v3/s{i:02d}"
    if isinstance(src, str) and src.endswith(".mp4"):
        tmp = f"/tmp/ofr{i}"; shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
        subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-r", "30", f"{tmp}/%04d.png"], check=True)
        for k, p in enumerate(sorted(glob.glob(f"{tmp}/*.png"))):
            g = grade(Image.open(p), k).convert("RGBA"); g.alpha_composite(ov); g.convert("RGB").save(p)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "30", "-i", f"{tmp}/%04d.png", "-c:v", "libx264",
                        "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", out + ".mp4"], check=True)
    else:
        im = Image.open(src) if isinstance(src, str) else src
        g = grade(im, i).convert("RGBA"); g.alpha_composite(ov); g.convert("RGB").save(out + ".jpg", quality=93)
    print("ok", i)
