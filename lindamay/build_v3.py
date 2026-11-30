import numpy as np, subprocess, os, glob, shutil
from PIL import Image, ImageDraw, ImageFont, ImageFilter
os.chdir("/home/claude/heist-frames/lindamay"); os.makedirs("v3", exist_ok=True)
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
def label(tag):  # small consistent kicker above headline
    return (tag, (150, 220, 230), 44)
SHOTS = [
 ("farm.mp4", [("THE MOST", (255,255,255), 120), ("EVIL WOMAN", RED, 120), ("EVER?", (255,255,255), 120)]),
 ("f_phone2.jpg", [label("GOING VIRAL"), ("SHARED BY", (255,255,255), 110), ("MILLIONS", RED, 110)]),
 ("f_frame.jpg", [label("ONE PROBLEM"), ("SHE NEVER", (255,255,255), 115), ("EXISTED", RED, 115)]),
 ("f_chair.jpg", [label("THE CLAIM"), ("\"LINDA MAY\"", (255,255,255), 110), ("A WIDOW IN IOWA", RED, 80)]),
 ("f_corn.jpg", [label("THE CLAIM"), ("17 PEOPLE", (255,255,255), 115), ("VANISHED", RED, 115)]),
 ("f_burn.jpg", [label("THE CLAIM"), ("A HIDDEN", (255,255,255), 115), ("ROOM", RED, 115)]),
 ("f_archive.jpg", [label("THE DES MOINES REGISTER"), ("IOWA ARCHIVES", (255,255,255), 100), ("1950 – 1977", RED, 100)]),
 ("f_film.jpg", [label("THE RESULT"), ("0 RECORDS", RED, 130), ("OF HER", (255,255,255), 100)]),
 ("ai.mp4", [label("THE TRUTH"), ("MADE WITH", (255,255,255), 115), ("AI", RED, 140)]),
 ("f_mag.jpg", [label("BEFORE YOU SHARE"), ("CHECK IT'S", (255,255,255), 115), ("REAL", RED, 120)]),
 ("f_phone2b.jpg", [("DID YOU", (255,255,255), 125), ("FALL FOR IT?", RED, 125)]),
]
# prepare special crops
b = Image.open("f_burn_src.jpg") if os.path.exists("f_burn_src.jpg") else None
for i, (src, lines) in enumerate(SHOTS, 1):
    ov = overlay(lines); out = f"v3/s{i:02d}"
    if src.endswith(".mp4"):
        tmp = f"/tmp/fr{i}"; shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
        subprocess.run(["ffmpeg", "-v", "error", "-i", f"v/{src}", "-r", "30", f"{tmp}/%04d.png"], check=True)
        for k, p in enumerate(sorted(glob.glob(f"{tmp}/*.png"))):
            g = grade(Image.open(p), k).convert("RGBA"); g.alpha_composite(ov); g.convert("RGB").save(p)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "30", "-i", f"{tmp}/%04d.png", "-c:v", "libx264",
                        "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", out + ".mp4"], check=True)
    else:
        g = grade(Image.open(src), i).convert("RGBA"); g.alpha_composite(ov); g.convert("RGB").save(out + ".jpg", quality=93)
    print("ok", i, src)
