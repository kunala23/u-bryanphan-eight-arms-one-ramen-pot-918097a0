"""Draw a square, wordless illustration: a focused octopus chef running a
busy ramen kitchen, all eight arms working at once. 1024x1024 PNG."""
import math
import os

from PIL import Image, ImageDraw

W = H = 1024
img = Image.new("RGB", (W, H), (58, 32, 28))
d = ImageDraw.Draw(img, "RGBA")

# Warm kitchen wall, hanging lanterns, shelves
for y in range(H):
    t = y / H
    d.line([(0, y), (W, y)], fill=(int(92 - 34 * t), int(48 - 16 * t), int(36 - 10 * t)))
for x in (140, 512, 884):
    d.line([(x, 0), (x, 70)], fill=(30, 18, 14), width=6)
    d.ellipse([x - 62, 66, x + 62, 196], fill=(238, 120, 52), outline=(150, 58, 30), width=5)
    d.ellipse([x - 34, 92, x + 34, 172], fill=(255, 196, 110))
    for yy in (104, 132, 160):
        d.arc([x - 58, yy - 22, x + 58, yy + 22], 0, 180, fill=(170, 70, 36), width=4)
d.rectangle([40, 250, 300, 268], fill=(96, 58, 34))
d.rectangle([724, 250, 984, 268], fill=(96, 58, 34))
for i, x in enumerate((80, 150, 220)):
    d.rounded_rectangle([x, 196, x + 44, 250], 8, fill=[(196, 84, 60), (84, 140, 120), (220, 170, 80)][i])
for i, x in enumerate((764, 834, 904)):
    d.rounded_rectangle([x, 196, x + 44, 250], 8, fill=[(84, 140, 120), (220, 170, 80), (196, 84, 60)][i])

# Counter
d.rectangle([0, 760, W, H], fill=(122, 74, 42))
d.rectangle([0, 760, W, 792], fill=(168, 104, 58))
for x in range(60, W, 150):
    d.line([(x, 792), (x - 24, H)], fill=(100, 60, 34), width=5)

OCTO = (226, 96, 110)
OCTO_D = (178, 62, 82)


def arm(points, width=34):
    d.line(points, fill=OCTO, width=width, joint="curve")
    x, y = points[-1]
    d.ellipse([x - width // 2, y - width // 2, x + width // 2, y + width // 2], fill=OCTO)
    for px, py in points[1:-1]:
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=(246, 170, 175))


def bowl(cx, cy, r=78, broth=(240, 178, 92)):
    d.pieslice([cx - r, cy - r // 2, cx + r, cy + r], 0, 180, fill=(44, 74, 110))
    d.ellipse([cx - r, cy - r // 3, cx + r, cy + r // 3], fill=(240, 238, 230))
    d.ellipse([cx - r + 12, cy - r // 3 + 8, cx + r - 12, cy + r // 3 - 8], fill=broth)
    for k in range(5):  # noodle swirls
        ox = cx - r // 2 + k * (r // 4)
        d.arc([ox - 18, cy - 14, ox + 18, cy + 14], 20, 330, fill=(250, 222, 150), width=6)
    d.ellipse([cx - 26, cy - 16, cx + 4, cy + 10], fill=(255, 250, 240))  # egg
    d.ellipse([cx - 17, cy - 9, cx - 5, cy + 3], fill=(245, 150, 40))
    for k in range(4):  # spring onions
        ox = cx + 18 + (k % 2) * 22
        oy = cy - 12 + (k // 2) * 18
        d.ellipse([ox, oy, ox + 12, oy + 12], outline=(70, 160, 80), width=4)
    for k in range(3):  # steam
        sx = cx - 34 + k * 34
        pts = [(sx + 12 * math.sin((cy - t) / 26), t) for t in range(cy - 30, cy - 118, -8)]
        d.line(pts, fill=(255, 255, 255, 170), width=7)


# Big ramen pot, left
d.rounded_rectangle([70, 560, 330, 770], 26, fill=(70, 74, 84), outline=(40, 42, 50), width=6)
d.ellipse([70, 528, 330, 596], fill=(246, 190, 104), outline=(40, 42, 50), width=6)
for k in range(7):
    ox = 104 + k * 32
    d.arc([ox - 20, 540, ox + 20, 580], 15, 340, fill=(252, 226, 158), width=7)
for k in range(4):
    sx = 120 + k * 54
    pts = [(sx + 14 * math.sin((530 - t) / 24), t) for t in range(520, 396, -8)]
    d.line(pts, fill=(255, 255, 255, 180), width=8)
d.rectangle([96, 770, 304, 800], fill=(52, 54, 62))
for x in (130, 200, 270):  # flames
    d.polygon([(x - 22, 800), (x, 838), (x + 22, 800)], fill=(244, 120, 40))
    d.polygon([(x - 11, 800), (x, 824), (x + 11, 800)], fill=(252, 196, 80))

# Octopus body behind counter
d.ellipse([362, 300, 662, 700], fill=OCTO)
d.ellipse([396, 330, 470, 470], fill=(240, 128, 140))  # highlight
for x, y in ((430, 380), (590, 360), (620, 460), (404, 500)):
    d.ellipse([x, y, x + 26, y + 26], fill=OCTO_D)
# Chef headband (hachimaki) with knot and red disc
d.rectangle([368, 392, 656, 452], fill=(248, 246, 240))
d.rectangle([368, 392, 656, 404], fill=(210, 204, 192))
d.ellipse([482, 400, 542, 448], fill=(206, 48, 48))
d.polygon([(656, 404), (716, 372), (700, 436), (656, 448)], fill=(248, 246, 240))
d.polygon([(656, 436), (724, 452), (686, 492), (656, 462)], fill=(232, 228, 218))
# Focused face: angled brows, determined eyes, small open mouth
d.line([(424, 492), (478, 510)], fill=(90, 30, 40), width=13)
d.line([(600, 492), (546, 510)], fill=(90, 30, 40), width=13)
for cx in (452, 572):
    d.ellipse([cx - 30, 508, cx + 30, 572], fill=(255, 255, 255))
    d.ellipse([cx - 15, 524, cx + 15, 564], fill=(34, 24, 30))
    d.ellipse([cx - 5, 528, cx + 7, 542], fill=(255, 255, 255))
d.ellipse([492, 596, 532, 634], fill=(120, 36, 48))
d.ellipse([500, 614, 524, 632], fill=(232, 110, 120))
for cx in (412, 612):  # blush
    d.ellipse([cx - 30, 576, cx + 30, 606], fill=(244, 140, 140, 160))
# Apron
d.polygon([(432, 668), (592, 668), (620, 790), (404, 790)], fill=(52, 96, 128))
d.rectangle([432, 668, 592, 694], fill=(240, 240, 234))

# Eight arms, eight jobs
arm([(380, 600), (300, 540), (238, 500)])                    # 1 stirs pot
d.line([(238, 500), (196, 560)], fill=(150, 100, 56), width=14)  # ladle handle
d.ellipse([168, 548, 224, 592], fill=(96, 100, 112))
arm([(366, 660), (272, 660), (196, 706)])                    # 2 holds pot side
arm([(392, 716), (330, 786), (300, 842)])                    # 3 reaches burner
arm([(470, 740), (452, 824), (470, 884)])                    # 4 on counter
arm([(560, 740), (586, 824), (566, 884)])                    # 5 on counter
arm([(640, 716), (716, 780), (770, 830)])                    # 6 serves bowl
arm([(660, 640), (760, 600), (836, 560)])                    # 7 lifts noodles
arm([(648, 560), (742, 478), (812, 420)])                    # 8 sprinkles seasoning
for k in range(9):  # seasoning sparkles
    x, y = 800 + (k % 3) * 26, 452 + (k // 3) * 30
    d.ellipse([x, y, x + 8, y + 8], fill=(120, 200, 110))
# Noodles lifted by chopsticks from a bowl on the right
bowl(850, 640, 92)
d.line([(836, 560), (884, 492)], fill=(120, 76, 40), width=9)
d.line([(852, 566), (912, 506)], fill=(120, 76, 40), width=9)
for k in range(6):
    x = 848 + k * 11
    pts = [(x + 8 * math.sin(t / 18), t) for t in range(512, 618, 8)]
    d.line(pts, fill=(252, 226, 158), width=6)
# Served bowls along the counter
bowl(770, 884, 84)
bowl(512, 918, 96)
bowl(238, 918, 84)
# Ticket rail with order slips (blank, wordless)
d.rectangle([724, 300, 984, 312], fill=(60, 40, 28))
for i, x in enumerate((744, 812, 880)):
    d.rectangle([x, 312, x + 52, 392], fill=(250, 246, 232))
    d.rectangle([x, 312, x + 52, 330], fill=[(206, 48, 48), (70, 160, 80), (240, 170, 60)][i])
    for yy in (344, 360, 376):
        d.line([(x + 8, yy), (x + 44, yy)], fill=(190, 184, 170), width=4)
# Motion ticks around busy arms
for x, y, a in ((300, 470, -30), (700, 520, 30), (770, 700, 40), (330, 760, -40)):
    for s in (-16, 0, 16):
        d.line([(x + s, y), (x + s + a // 2, y - 26)], fill=(255, 214, 130), width=6)

os.makedirs("/output", exist_ok=True)
img.save("/output/entry.png")
print(f"wrote /output/entry.png {img.size[0]}x{img.size[1]} {os.path.getsize('/output/entry.png')} bytes")
