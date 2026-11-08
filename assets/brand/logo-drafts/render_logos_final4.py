"""최종 후보 4개(2-A, 2-B, 2-L, 2-K)를 실제 사용 크기별로 비교."""
import os
from PIL import Image, ImageDraw, ImageFont
from render_logos import HERE, INK, FONT_FALLBACK, opt2a, opt2b, circle
from render_logos_round3 import STOPS, opt2k, opt2l

CANDS = [
    ("2-A. 하이라이트", opt2a(STOPS)),
    ("2-B. ■ 기호", opt2b(STOPS)),
    ("2-L. 말풍선", opt2l()),
    ("2-K. 성장 막대", opt2k()),
]
# (라벨, 지름 px): 실제로 쓰이는 대략적인 크기
SIZES = [("프로필 화면", 160), ("피드·검색 결과", 64), ("댓글·알림", 36)]

col, pad, top_h = 300, 40, 300
W = pad * 2 + 170 + col * len(CANDS)
H = pad + top_h + 60 + sum(s + 50 for _, s in SIZES) + 40
out = Image.new("RGB", (W, H), "#FFFFFF")
d = ImageDraw.Draw(out)
lab = ImageFont.truetype(FONT_FALLBACK, 22)
small = ImageFont.truetype(FONT_FALLBACK, 18)

for i, (name, img) in enumerate(CANDS):
    cx = pad + 170 + col * i
    out.paste(img.resize((260, 260), Image.LANCZOS), (cx, pad))
    d.text((cx, pad + 270), name, font=lab, fill=INK)

y = pad + top_h + 60
for label, size in SIZES:
    d.text((pad, y + size // 2 - 10), f"{label}\n({size}px)", font=small, fill="#555555")
    for i, (_, img) in enumerate(CANDS):
        cx = pad + 170 + col * i + (260 - size) // 2
        sm, mask = circle(img, size)
        out.paste(sm, (cx, y), mask)
    y += size + 50

out.save(os.path.join(HERE, "logo-compare-final4.png"))
print("done")
