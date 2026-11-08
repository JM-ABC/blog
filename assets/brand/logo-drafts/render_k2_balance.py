"""K-2 균형 비교: 막대 위치 왼쪽/가운데/오른쪽/전체 폭."""
import os
from PIL import Image, ImageDraw, ImageFont
import render_logos as R
import render_logos_round4 as K
from render_k2_refine import refined

items = [
    ("① 지금 (왼쪽)", "left"),
    ("② 오른쪽", "right"),
    ("③ 가운데", "center"),
    ("④ 첫 줄 폭 전체", "full"),
]
imgs = []
for name, pos in items:
    img = K.fit(refined(bars_pos=pos))
    img.save(os.path.join(R.HERE, f"logo-2k2-bars-{pos}.png"))
    imgs.append((name, img))

col, pad, sizes = 320, 40, [280, 64, 36]
lab = ImageFont.truetype(R.FONT_FALLBACK, 22)
W = pad * 2 + col * len(imgs)
H = pad + 44 + sum(s + 30 for s in sizes)
sheet = Image.new("RGB", (W, H), "#FFFFFF")
d = ImageDraw.Draw(sheet)
for i, (name, img) in enumerate(imgs):
    cx = pad + col * i
    d.text((cx, pad), name, font=lab, fill="#111111")
    y = pad + 44
    for s in sizes:
        sheet.paste(img.resize((s, s), Image.LANCZOS), (cx + (280 - s) // 2, y), K.circ(s))
        y += s + 30
sheet.save(os.path.join(R.HERE, "logo-compare-k2-balance.png"))
print("done")
