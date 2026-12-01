"""Demo 'TV' frames for the simulator build (no camera there): an original game scene with a
dialogue box, same as docs/demo. Written into Braidy/Assets.xcassets/DemoScreenN.imageset."""
import json, os
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1920, 1080
BOLD = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
LINES = [
    ("Pip", "Oh! You're finally awake! I've been waiting all morning."),
    ("Grandma Fern", "Pip, let our guest breathe. Would you like some berry tea, dear?"),
    ("Pip", "No time for tea! The moon bell is ringing, and that only happens once a year!"),
]

def wrap(d, text, font, width):
    words, out, line = text.split(), [], ""
    for w in words:
        t = (line + " " + w).strip()
        if d.textlength(t, font=font) <= width: line = t
        else: out.append(line); line = w
    out.append(line)
    return out

def frame(name, text):
    im = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(im)
    for y in range(H):                      # sky then grass
        if y < H * 0.45:
            t = y / (H * 0.45); c = (int(43 + 31 * t), int(26 + 32 * t), int(92 + 51 * t))
        else:
            t = (y - H * 0.45) / (H * 0.55); c = (int(124 - 61 * t), int(196 - 58 * t), int(106 - 46 * t))
        d.line([(0, y), (W, y)], fill=c)
    d.ellipse([-190, 410, 960, 735], fill=(90, 168, 79))
    d.ellipse([860, 430, 2200, 800], fill=(79, 154, 70))
    d.ellipse([1580, 80, 1740, 240], fill=(255, 246, 200))
    d.rectangle([270, 330, 560, 470], fill=(199, 116, 74))
    d.polygon([(230, 335), (415, 200), (600, 335)], fill=(122, 59, 46))
    import math
    for k in range(3):                      # hearts
        x, y = 70 + k * 62, 62
        d.ellipse([x - 22, y - 16, x + 2, y + 8], fill=(255, 79, 120))
        d.ellipse([x - 2, y - 16, x + 22, y + 8], fill=(255, 79, 120))
        d.polygon([(x - 22, y - 2), (x + 22, y - 2), (x, y + 26)], fill=(255, 79, 120))
    cx, cy = 300, 62                        # star + score
    pts = [(cx + (26 if j % 2 == 0 else 11) * math.cos(math.radians(-90 + 36 * j)),
            cy + (26 if j % 2 == 0 else 11) * math.sin(math.radians(-90 + 36 * j))) for j in range(10)]
    d.polygon(pts, fill=(255, 214, 80))
    d.text((338, 34), "120", font=ImageFont.truetype(BOLD, 44), fill=(255, 255, 255))
    # dialogue box
    box = [115, 700, W - 115, 1030]
    d.rounded_rectangle(box, radius=34, fill=(10, 8, 30), outline=(255, 255, 255), width=10)
    body = ImageFont.truetype(BOLD, 60)
    y = 770
    for ln in wrap(d, text, body, box[2] - box[0] - 140):
        d.text((box[0] + 70, y), ln, font=body, fill=(255, 255, 255)); y += 84
    if name:
        tag = ImageFont.truetype(BOLD, 50)
        tw = d.textlength(name, font=tag)
        d.rounded_rectangle([box[0] + 60, 655, box[0] + 60 + tw + 56, 735], radius=16, fill=(255, 214, 80))
        d.text((box[0] + 88, 662), name, font=tag, fill=(26, 18, 54))
    d.polygon([(W - 200, 985), (W - 160, 985), (W - 180, 1010)], fill=(255, 255, 255))
    # a touch of "photographed TV": slight softness and vignette
    im = im.filter(ImageFilter.GaussianBlur(1.2))
    vig = Image.new("L", (W, H), 0)
    ImageDraw.Draw(vig).ellipse([-300, -250, W + 300, H + 250], fill=255)
    vig = vig.filter(ImageFilter.GaussianBlur(160))
    return Image.composite(im, Image.new("RGB", (W, H), (8, 6, 14)), vig)

for i, (name, text) in enumerate(LINES, 1):
    folder = f"../Braidy/Assets.xcassets/DemoScreen{i}.imageset"
    os.makedirs(folder, exist_ok=True)
    frame(name, text).save(f"{folder}/DemoScreen{i}.jpg", quality=85)
    json.dump({"images": [{"idiom": "universal", "filename": f"DemoScreen{i}.jpg"}],
               "info": {"author": "xcode", "version": 1}}, open(f"{folder}/Contents.json", "w"), indent=2)
print("ok")
