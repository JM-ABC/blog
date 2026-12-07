"""마침표 1.5배: 단색 라즈베리 vs 점에만 그라데이션 (코랄→라즈베리, 기존 코랄→핑크)"""
import os
from PIL import Image, ImageDraw, ImageFont
import render_v11 as r
from render_v11 import v9, F, S, INK, PAPER, WHITE, BLACK_F, SEMI_F, MED_F, REG_F, RASP, SIZE

HERE = os.path.dirname(os.path.abspath(__file__))
FILLS = [
    ("solid", "단색 라즈베리 #D6336C", None),
    ("grad-rasp", "그라데이션 코랄→라즈베리", ((255, 129, 133), (214, 51, 108))),
    ("grad-old", "그라데이션 기존 코랄→핑크", ((255, 129, 133), (220, 105, 190))),
]


def grad_dot(im, cx, cy, rr, c0, c1):
    n = int(rr * 2 * S) + 2
    g = Image.new("RGB", (n, n))
    px = g.load()
    for yy in range(n):
        for xx in range(n):
            t = min(1, max(0, (xx + yy) / (2 * (n - 1))))
            px[xx, yy] = tuple(int(c0[i] + (c1[i] - c0[i]) * t) for i in range(3))
    mk = Image.new("L", (n, n), 0)
    ImageDraw.Draw(mk).ellipse([0, 0, n - 1, n - 1], fill=255)
    im.paste(g, (int((cx - rr) * S), int((cy - rr) * S)), mk)


def draw(dark, fill):
    bg, fg = (INK, PAPER) if dark else (PAPER, INK)
    sub = (170, 165, 157) if dark else (120, 115, 108)
    im, d = v9.canvas(500, 500, bg)
    fb, fr = F(BLACK_F, SIZE), F(REG_F, SIZE)
    a, b = fb.getlength("커머스") / S, fr.getlength("의 모든 것") / S
    rr = SIZE * 0.085 * 1.5
    x = 250 - (a + b + rr * 2.6) / 2
    base = 262
    d.text((x * S, base * S), "커머스", font=fb, fill=fg, anchor="ls")
    d.text(((x + a) * S, base * S), "의 모든 것", font=fr, fill=fg, anchor="ls")
    cx, cy = x + a + b + rr * 1.6, base - rr
    if fill is None:
        d.ellipse([(cx - rr) * S, (cy - rr) * S, (cx + rr) * S, (cy + rr) * S], fill=RASP)
    else:
        grad_dot(im, cx, cy, rr, *fill)
        d = ImageDraw.Draw(im)
    fe = F(SEMI_F, SIZE * 0.24)
    tr = SIZE * 0.085
    s = "COMMERCE INSIGHT"
    we = sum(fe.getlength(c) / S + tr for c in s) - tr
    ex = 250 - we / 2
    for c in s:
        d.text((ex * S, (base + SIZE * 0.58) * S), c, font=fe, fill=sub, anchor="lm")
        ex += fe.getlength(c) / S + tr
    return v9.down(im)


def main():
    pad, t = 40, 320
    W = pad * 2 + 3 * (t + 20)
    board = Image.new("RGB", (W, pad + 2 * (t + 210) + 20), WHITE)
    bd = ImageDraw.Draw(board)
    lab = ImageFont.truetype(BLACK_F, 26)
    sm = ImageFont.truetype(MED_F, 16)
    y = pad
    for dark in [False, True]:
        bd.text((pad, y), "마침표 1.5배 · " + ("어두운" if dark else "밝은"), font=lab, fill=INK)
        for j, (key, name, fill) in enumerate(FILLS):
            img = draw(dark, fill)
            img.save(os.path.join(HERE, f"v11-period15-{key}-{'dark' if dark else 'light'}.png"))
            x = pad + j * (t + 20)
            bd.text((x, y + 40), name, font=sm, fill=(120, 120, 120))
            board.paste(img.resize((t, t), Image.LANCZOS), (x, y + 64))
            bd.rectangle([x, y + 64, x + t - 1, y + 64 + t - 1], outline=(225, 225, 225))
            # 점 확대 + 90px 프로필
            ci, mk = r.circle(img, 90)
            board.paste(ci, (x + 20, y + 64 + t + 14), mk)
            crop = img.crop((390, 205, 470, 285)).resize((90, 90), Image.LANCZOS)
            board.paste(crop, (x + 140, y + 64 + t + 14))
            bd.text((x + 240, y + 64 + t + 50), "← 점 확대", font=sm, fill=(150, 150, 150))
        y += t + 210
    board.save(os.path.join(HERE, "v11-period-dot-compare.png"))
    print("ok")


if __name__ == "__main__":
    main()
