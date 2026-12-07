"""v10: 사용자가 고른 2종(핑크 배경 워드마크, B4 렌즈 손잡이 백)을 500x500 썸네일로
색 비교: 현재 핑크(#EC5C96) vs 한 톤 깊은 라즈베리(#D6336C)
- 핑크 배경 위 글자는 대비 기준(WCAG)에 맞춰 색을 고름: 현재 핑크엔 검정, 라즈베리엔 흰색
- '의 모든 것'은 작은 크기에서 흐려지지 않게 Light 대신 Regular
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "v9"))
import render_v9 as v9  # noqa: E402
from render_v9 import F, S, INK, PAPER, WHITE, BLACK_F, SEMI_F, MED_F  # noqa: E402

REG_F = os.path.join(v9.FONTS, "Pretendard-Regular.otf")
SZ = 500
PINKS = {"current": (236, 92, 150), "raspberry": (214, 51, 108)}


def lum(c):
    def ch(v):
        v /= 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(x) for x in c)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    la, lb = sorted([lum(a), lum(b)], reverse=True)
    return (la + 0.05) / (lb + 0.05)


def english(d, cx, y, size, tr, col):
    fe = F(SEMI_F, size)
    s = "COMMERCE INSIGHT"
    we = sum(fe.getlength(c) / S + tr for c in s) - tr
    ex = cx - we / 2
    for c in s:
        d.text((ex * S, y * S), c, font=fe, fill=col, anchor="lm")
        ex += fe.getlength(c) / S + tr


def wm_square(pink):
    """핑크 배경 워드마크, 두 줄"""
    txt = INK if contrast(pink, INK) >= contrast(pink, WHITE) else WHITE
    sub = tuple(int(txt[i] * 0.75 + pink[i] * 0.25) for i in range(3))
    im, d = v9.canvas(SZ, SZ, pink)
    size = 100
    fb, fr = F(BLACK_F, size), F(REG_F, size)
    a, b = fb.getlength("커머스") / S, fr.getlength("의") / S
    x = 250 - (a + b) / 2
    d.text((x * S, 228 * S), "커머스", font=fb, fill=txt, anchor="ls")
    d.text(((x + a) * S, 228 * S), "의", font=fr, fill=txt, anchor="ls")
    d.text((250 * S, 344 * S), "모든 것", font=fr, fill=txt, anchor="ms")
    english(d, 250, 396, 19, 6.5, sub)
    return v9.down(im)


def wm_icon(pink):
    txt = INK if contrast(pink, INK) >= contrast(pink, WHITE) else WHITE
    im, d = v9.canvas(SZ, SZ, pink)
    d.text((250 * S, 250 * S), "커머스", font=F(BLACK_F, 128), fill=txt, anchor="mm")
    return v9.down(im)


def lens_bag(d, x, y, w, fg, bg, pink):
    cx = x + w / 2
    rr = w * 0.3
    th = w * 0.11
    ccy = y + rr
    d.ellipse([(cx - rr) * S, (ccy - rr) * S, (cx + rr) * S, (ccy + rr) * S], fill=pink)
    d.ellipse([(cx - rr + th) * S, (ccy - rr + th) * S, (cx + rr - th) * S, (ccy + rr - th) * S], fill=bg)
    body_top = ccy + rr * 0.35
    h = w * 0.78
    d.rounded_rectangle([x * S, body_top * S, (x + w) * S, (body_top + h) * S], radius=int(w * 0.06 * S), fill=fg)


def bag_square(pink, dark=False):
    bg, fg = (INK, PAPER) if dark else (PAPER, INK)
    sub = (165, 160, 152) if dark else (125, 120, 112)
    im, d = v9.canvas(SZ, SZ, bg)
    lens_bag(d, 250 - 75, 62, 150, fg, bg, pink)
    size = 54
    fb, fr = F(BLACK_F, size), F(REG_F, size)
    a, b = fb.getlength("커머스") / S, fr.getlength("의 모든 것") / S
    x = 250 - (a + b) / 2
    d.text((x * S, 356 * S), "커머스", font=fb, fill=fg, anchor="ls")
    d.text(((x + a) * S, 356 * S), "의 모든 것", font=fr, fill=fg, anchor="ls")
    english(d, 250, 396, 17, 5.5, sub)
    return v9.down(im)


def bag_icon(pink, dark=False):
    bg, fg = (INK, PAPER) if dark else (PAPER, INK)
    im, d = v9.canvas(SZ, SZ, bg)
    w = 250
    lens_bag(d, 250 - w / 2, 250 - (w * 0.6 + w * 0.3 * 0.35 + w * 0.78 - w * 0.6) / 2 - 75, w, fg, bg, pink)
    return v9.down(im)


def circle(img, sz):
    mk = Image.new("L", (sz * 4, sz * 4), 0)
    ImageDraw.Draw(mk).ellipse([0, 0, sz * 4, sz * 4], fill=255)
    return img.resize((sz, sz), Image.LANCZOS), mk.resize((sz, sz), Image.LANCZOS)


def main():
    cur, ras = PINKS["current"], PINKS["raspberry"]
    rows = [
        ("핑크 배경 워드마크", [("지금 핑크 #EC5C96 + 검정 글자", wm_square(cur), wm_icon(cur)),
                          ("라즈베리 #D6336C + 흰 글자", wm_square(ras), wm_icon(ras))]),
        ("렌즈 손잡이 쇼핑백", [("지금 핑크 #EC5C96", bag_square(cur), bag_icon(cur)),
                          ("라즈베리 #D6336C", bag_square(ras), bag_icon(ras))]),
    ]
    pad = 40
    W = pad * 2 + 500 * 2 + 30
    board = Image.new("RGB", (W, 3000), WHITE)
    bd = ImageDraw.Draw(board)
    big = ImageFont.truetype(BLACK_F, 34)
    sub = ImageFont.truetype(MED_F, 18)
    y = pad
    for title, items in rows:
        bd.text((pad, y), f"{title} · 500×500", font=big, fill=INK)
        y += 58
        for k, (nm, sq, ic) in enumerate(items):
            x = pad + k * 530
            bd.text((x, y), nm, font=sub, fill=(110, 110, 110))
            board.paste(sq, (x, y + 30))
            bd.rectangle([x, y + 30, x + 499, y + 529], outline=(225, 225, 225))
            key = ("wm" if "워드" in title else "bag") + "-" + ("current" if k == 0 else "raspberry")
            sq.save(os.path.join(HERE, f"v10-{key}-500.png"))
            ic.save(os.path.join(HERE, f"v10-{key}-icon-500.png"))
            cx = x
            for sz in [100, 52, 36]:
                for j, src in enumerate([sq, ic]):
                    pass
            # 작은 크기: 썸네일 그대로 / 프로필용 아이콘
            yy = y + 545
            bd.text((x, yy), "줄였을 때 (썸네일 그대로 · 아이콘만)", font=ImageFont.truetype(MED_F, 15), fill=(140, 140, 140))
            cx = x
            for src in [sq, ic]:
                for sz in [100, 52, 36]:
                    ci, mk = circle(src, sz)
                    board.paste(ci, (cx, yy + 28 + (100 - sz) // 2), mk)
                    cx += sz + 16
                cx += 20
        y += 545 + 150
    board.crop((0, 0, W, y)).save(os.path.join(HERE, "v10-compare.png"))
    for n, c in PINKS.items():
        print(n, "vs 검정 %.1f" % contrast(c, INK), "vs 흰색 %.1f" % contrast(c, WHITE), "vs 미색 %.1f" % contrast(c, PAPER))


if __name__ == "__main__":
    main()
