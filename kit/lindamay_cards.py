src = open("/home/claude/heist-frames/kit/gta_shorts_cards.py").read()
exec(src.split("# hacker")[0])
def stamp(c, x, y, s, col=R, rot=-12, size=150):
    from PIL import Image as I, ImageDraw as D
    lay = I.new("RGBA", (p(1100), p(320)), (0, 0, 0, 0)); d = D.Draw(lay)
    d.rounded_rectangle([p(20), p(20), p(1080), p(300)], radius=p(30), outline=col + (255,), width=p(14))
    d.text((p(550), p(160)), s, font=font(FB, size), fill=col + (255,), anchor="mm")
    lay = lay.rotate(rot, expand=True, resample=I.BICUBIC)
    c.img.paste(lay, (p(x) - lay.width // 2, p(y) - lay.height // 2), lay); c.d = ImageDraw.Draw(c.img)
def phone(c):
    c.rect(700, 140, 1220, 1000, fill=(14, 8, 26), outline=TEAL, w=6, r=50)
    c.rect(740, 220, 1180, 640, fill=(40, 22, 60), r=20); c.text(960, 430, "?", 220, (120, 100, 150), anchor="mm")
    for i, (ic, n) in enumerate((("♥", "2.1M"), ("↻", "480K"), ("✉", "96K"))):
        c.text(800 + i * 150, 720, n, 40, PINK, anchor="mm")
    c.text(960, 860, "SHARED EVERYWHERE", 44, anchor="mm")
N(701, lambda c: (c.text(960, 300, "THE MOST EVIL", 130, anchor="mm"), c.text(960, 450, "WOMAN EVER?", 130, R, anchor="mm"), c.text(960, 610, "the viral true-crime story everyone is sharing", 46, TEAL, f=FR, anchor="mm"))).save("l1")
def ph(c):
    c.rect(700, 140, 1220, 1000, fill=(14, 8, 26), outline=TEAL, w=6, r=50)
    c.rect(740, 220, 1180, 640, fill=(40, 22, 60), r=20); c.text(960, 430, "?", 220, (120, 100, 150), anchor="mm")
    c.text(960, 760, "SHARED", 70, PINK, anchor="mm"); c.text(960, 860, "EVERYWHERE", 70, anchor="mm")
N(702, ph).save("l2")
N(703, lambda c: (c.text(960, 250, "THERE'S ONE PROBLEM", 60, TEAL, anchor="mm"), stamp(c, 960, 520, "SHE NEVER EXISTED", R, -8, 100))).save("l3")
N(704, lambda c: (c.text(960, 200, "WHAT THE VIDEOS CLAIM", 50, TEAL, anchor="mm"), c.text(960, 400, "\"LINDA MAY\"", 140, anchor="mm"), c.text(960, 560, "a widow from a small town in Iowa", 54, f=FR, anchor="mm"), c.text(960, 680, "CLAIM", 44, Y, anchor="mm"))).save("l4")
N(705, big("17 VANISHED?", "near her farm, the videos say", "THE CLAIM", Y)).save("l5")
N(706, big("A HIDDEN ROOM?", "\"found after a fire\"", "THE CLAIM", Y)).save("l6")
def archive(c):
    c.text(960, 160, "THE DES MOINES REGISTER CHECKED", 50, TEAL, anchor="mm")
    for i in range(6):
        x = 260 + i * 240; c.rect(x, 280, x + 200, 640, fill=(40, 30, 20), outline=(150, 120, 80), w=4, r=8)
        c.text(x + 100, 460, str(1950 + i * 5), 40, (210, 190, 150), anchor="mm")
    c.text(960, 760, "IOWA ARCHIVES 1950–1977", 60, anchor="mm"); c.text(960, 860, "0 RECORDS", 90, R, anchor="mm")
N(707, archive).save("l7")
N(708, lambda c: (c.text(960, 260, "SOME LABELLED FICTION.", 70, anchor="mm"), c.text(960, 370, "MANY NOT.", 90, R, anchor="mm"), stamp(c, 960, 640, "MADE WITH AI", PINK, 6, 120))).save("l8")
N(709, big("CHECK IT'S REAL", "before you share the next shocking story", "MR EVERYTHING'S VERDICT", G)).save("l9")
N(710, lambda c: (c.text(960, 380, "DID YOU", 150, anchor="mm"), c.text(960, 540, "FALL FOR IT?", 150, R, anchor="mm"), c.text(960, 690, "tell me in the comments", 52, TEAL, anchor="mm"))).save("l10")
print("ok")
