"""v11: 사용자가 고른 한 줄 워드마크(미색/검정) + 작은 포인트 하나, 글씨 키움
포인트 4종(라즈베리 #D6336C): 마침표 / '커머스' 밑줄 / '스'의 가로획 / 영문 앞 점
글씨는 동그라미 프로필로 잘려도 안 잘리도록 가로 400px(500 기준)까지 키움
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "v9"))
import render_v9 as v9  # noqa: E402
from render_v9 import F, S, INK, PAPER, WHITE, BLACK_F, SEMI_F, MED_F  # noqa: E402

REG_F = os.path.join(v9.FONTS, "Pretendard-Regular.otf")
RASP = (214, 51, 108)
SZ = 500
TARGET_W = 400


def fit_size():
    size = 40
    while True:
        w = (F(BLACK_F, size + 1).getlength("커머스") + F(REG_F, size + 1).getlength("의 모든 것")) / S
        if w > TARGET_W:
            return size
        size += 1


SIZE = fit_size()


def draw(dark, accent):
    bg, fg = (INK, PAPER) if dark else (PAPER, INK)
    sub = (170, 165, 157) if dark else (120, 115, 108)
    im, d = v9.canvas(SZ, SZ, bg)
    fb, fr = F(BLACK_F, SIZE), F(REG_F, SIZE)
    a = fb.getlength("커머스") / S
    b = fr.getlength("의 모든 것") / S
    x = 250 - (a + b) / 2
    base = 262
    if accent == "bar":
        # '스'의 가로획만 라즈베리로: 글자를 마스크로 그려 맨 아래 가로획 영역만 다른 색
        d.text((x * S, base * S), "커머", font=fb, fill=fg, anchor="ls")
        xs = x + fb.getlength("커머") / S
        m = Image.new("L", im.size, 0)
        ImageDraw.Draw(m).text((xs * S, base * S), "스", font=fb, fill=255, anchor="ls")
        x0, y0, x1, y1 = m.getbbox()
        px = m.load()
        gw = x1 - x0
        rows = []
        for yy in range(y1 - 1, y0, -1):
            if sum(1 for xx in range(x0, x1, 2) if px[xx, yy] > 128) * 2 > gw * 0.7:
                rows.append(yy)
            elif rows:
                break
        top = min(rows) - 2
        upper = m.copy()
        ImageDraw.Draw(upper).rectangle([0, top, im.width, im.height], fill=0)
        lower = m.copy()
        ImageDraw.Draw(lower).rectangle([0, 0, im.width, top], fill=0)
        im.paste(Image.new("RGB", im.size, fg), (0, 0), upper)
        im.paste(Image.new("RGB", im.size, RASP), (0, 0), lower)
        d = ImageDraw.Draw(im)
    else:
        d.text((x * S, base * S), "커머스", font=fb, fill=fg, anchor="ls")
    d.text(((x + a) * S, base * S), "의 모든 것", font=fr, fill=fg, anchor="ls")
    if accent == "period":
        r = SIZE * 0.085
        cx = x + a + b + r * 1.6
        d.ellipse([(cx - r) * S, (base - 2 * r) * S, (cx + r) * S, base * S], fill=RASP)
    if accent == "underline":
        th = SIZE * 0.075
        d.rectangle([x * S, (base + SIZE * 0.16) * S, (x + a) * S, (base + SIZE * 0.16 + th) * S], fill=RASP)
    # 영문
    fe = F(SEMI_F, SIZE * 0.24)
    tr = SIZE * 0.085
    s = "COMMERCE INSIGHT"
    we = sum(fe.getlength(c) / S + tr for c in s) - tr
    ey = base + SIZE * 0.58
    ex = 250 - we / 2
    if accent == "dot":
        r = SIZE * 0.05
        dx = ex - r * 4
        d.ellipse([(dx - r) * S, (ey - r) * S, (dx + r) * S, (ey + r) * S], fill=RASP)
        ex += r * 2
    for c in s:
        d.text((ex * S, ey * S), c, font=fe, fill=sub, anchor="lm")
        ex += fe.getlength(c) / S + tr
    return v9.down(im)


ACCENTS = [
    ("none", "포인트 없음 (글씨만 키움)"),
    ("period", "① 마침표"),
    ("underline", "② '커머스' 밑줄"),
    ("bar", "③ '스'의 가로획"),
    ("dot", "④ 영문 앞 점"),
]


def circle(img, sz):
    mk = Image.new("L", (sz * 4, sz * 4), 0)
    ImageDraw.Draw(mk).ellipse([0, 0, sz * 4, sz * 4], fill=255)
    return img.resize((sz, sz), Image.LANCZOS), mk.resize((sz, sz), Image.LANCZOS)


def main():
    pad, t = 40, 360
    W = pad * 2 + t * 2 + 20 + 330
    rowh = 40 + t + 30
    board = Image.new("RGB", (W, pad + rowh * len(ACCENTS) + 20), WHITE)
    bd = ImageDraw.Draw(board)
    lab = ImageFont.truetype(BLACK_F, 26)
    sm = ImageFont.truetype(MED_F, 15)
    for i, (key, name) in enumerate(ACCENTS):
        y = pad + i * rowh
        bd.text((pad, y), name, font=lab, fill=INK)
        light, dark = draw(False, key), draw(True, key)
        light.save(os.path.join(HERE, f"v11-{key}-light-500.png"))
        dark.save(os.path.join(HERE, f"v11-{key}-dark-500.png"))
        board.paste(light.resize((t, t), Image.LANCZOS), (pad, y + 40))
        bd.rectangle([pad, y + 40, pad + t - 1, y + 40 + t - 1], outline=(225, 225, 225))
        board.paste(dark.resize((t, t), Image.LANCZOS), (pad + t + 20, y + 40))
        ix = pad + 2 * t + 50
        for j, src in enumerate([light, dark]):
            cx = ix
            yy = y + 60 + j * 170
            for sz in [150, 90]:
                ci, mk = circle(src, sz)
                board.paste(ci, (cx, yy + (150 - sz) // 2), mk)
                cx += sz + 20
            if i == 0 and j == 0:
                bd.text((ix, y + 40), "150px · 90px (브런치 프로필 정도)", font=sm, fill=(140, 140, 140))
    board.save(os.path.join(HERE, "v11-compare.png"))
    print("ok", SIZE, board.size)


if __name__ == "__main__":
    main()
