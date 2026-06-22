from PIL import Image, ImageDraw, ImageFont

# Palette « Vendanges »
WINE      = (110, 32, 49)
WINE_DARK = (81, 23, 36)
GOLD      = (199, 154, 62)
CREAM     = (246, 239, 225)

SERIF = "C:/Windows/Fonts/georgiab.ttf"   # Georgia Bold
SANS  = "C:/Windows/Fonts/segoeui.ttf"

def vgrad(img, top, bot):
    d = ImageDraw.Draw(img)
    W, H = img.size
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)],
               fill=tuple(int(top[i] + (bot[i]-top[i])*t) for i in range(3)))

# ---------- OG image 1200x630 ----------
W, H = 1200, 630
og = Image.new("RGB", (W, H), WINE)
vgrad(og, WINE, WINE_DARK)
d = ImageDraw.Draw(og)

# gold frame
d.rectangle([26, 26, W-26, H-26], outline=GOLD, width=3)

# top label
lab = ImageFont.truetype(SANS, 26)
top = "VILLE DE BORDEAUX"
tw = d.textlength(top, font=lab)
d.text(((W-tw)/2, 92), top, font=lab, fill=GOLD)

# wordmark  Bord • O
serif = ImageFont.truetype(SERIF, 168)
left, right = "Bord", "O"
lw = d.textlength(left, font=serif)
rw = d.textlength(right, font=serif)
dot, gap = 26, 18
total = lw + gap + dot + gap + rw
x = (W - total) / 2
asc, desc = serif.getmetrics()
th = asc + desc
y = (H - th) / 2 - 6
d.text((x, y), left, font=serif, fill=CREAM)
cx = x + lw + gap + dot/2
cy = y + th*0.52
d.ellipse([cx-dot/2, cy-dot/2, cx+dot/2, cy+dot/2], fill=GOLD)
d.text((x + lw + gap + dot + gap, y), right, font=serif, fill=CREAM)

# gold rule + subtitle
ry = y + th + 18
d.line([(W/2-150, ry), (W/2+150, ry)], fill=GOLD, width=2)
sub = ImageFont.truetype(SANS, 34)
st = "Fontaines & points d'eau · Bordeaux"
sw = d.textlength(st, font=sub)
d.text(((W-sw)/2, ry+22), st, font=sub, fill=CREAM)

og.save("og-image.png", "PNG")
print("og-image.png", og.size)

# ---------- icons ----------
def icon(size, fs, path):
    im = Image.new("RGB", (size, size), WINE)
    dd = ImageDraw.Draw(im)
    f = ImageFont.truetype(SERIF, fs)
    a, de = f.getmetrics()
    tw = dd.textlength("B", font=f)
    dd.text(((size-tw)/2, (size-(a+de))/2), "B", font=f, fill=GOLD)
    im.save(path, "PNG")
    print(path, im.size)

icon(180, 120, "apple-touch-icon.png")
icon(64,  44,  "favicon.png")
