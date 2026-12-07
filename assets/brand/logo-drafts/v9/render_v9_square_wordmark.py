"""I4 워드마크(쇼핑백 없음, '커머스' 핑크) 500x500 정사각 버전
W1 한 줄형  W2 두 줄형(커머스의 / 모든 것)  W3 '커머스'만(작은 크기용) 2색
"""
import os

from PIL import Image, ImageDraw, ImageFont

import render_v9 as v9
from render_v9 import F, S, INK, PAPER, PINK, WHITE, BLACK_F, LIGHT_F, SEMI_F, MED_F

HERE = os.path.dirname(os.path.abspath(__file__))
SZ = 500


def cols(dark):
    bg, fg = (INK, PAPER) if dark else (PAPER, INK)
    sub = (165, 160, 152) if dark else (125, 120, 112)
    return bg, fg, sub


def english(d, cx, y, size, tr, col):
    fe = F(SEMI_F, size)
    s = "COMMERCE INSIGHT"
    we = sum(fe.getlength(c) / S + tr for c in s) - tr
    ex = cx - we / 2
    for c in s:
        d.text((ex * S, y * S), c, font=fe, fill=col, anchor="lm")
        ex += fe.getlength(c) / S + tr


def w1(dark):
    bg, fg, sub = cols(dark)
    im, d = v9.canvas(SZ, SZ, bg)
    size = 60
    fb, fl = F(BLACK_F, size), F(LIGHT_F, size)
    a, b = fb.getlength("커머스") / S, fl.getlength("의 모든 것") / S
    x = 250 - (a + b) / 2
    d.text((x * S, 262 * S), "커머스", font=fb, fill=PINK, anchor="ls")
    d.text(((x + a) * S, 262 * S), "의 모든 것", font=fl, fill=fg, anchor="ls")
    english(d, 250, 302, 18, 6, sub)
    return v9.down(im)


def w2(dark):
    bg, fg, sub = cols(dark)
    im, d = v9.canvas(SZ, SZ, bg)
    size = 104
    fb, fl = F(BLACK_F, size), F(LIGHT_F, size)
    a = fb.getlength("커머스") / S
    b = fl.getlength("의") / S
    x = 250 - (a + b) / 2
    d.text((x * S, 228 * S), "커머스", font=fb, fill=PINK, anchor="ls")
    d.text(((x + a) * S, 228 * S), "의", font=fl, fill=fg, anchor="ls")
    d.text((250 * S, 346 * S), "모든 것", font=fl, fill=fg, anchor="ms")
    english(d, 250, 398, 19, 6.5, sub)
    return v9.down(im)


def w3(bg, fg):
    im, d = v9.canvas(SZ, SZ, bg)
    d.text((250 * S, 250 * S), "커머스", font=F(BLACK_F, 128), fill=fg, anchor="mm")
    return v9.down(im)


def circle(img, sz):
    mk = Image.new("L", (sz * 4, sz * 4), 0)
    ImageDraw.Draw(mk).ellipse([0, 0, sz * 4, sz * 4], fill=255)
    return img.resize((sz, sz), Image.LANCZOS), mk.resize((sz, sz), Image.LANCZOS)


def main():
    items = [("W1 한 줄형 · 밝은", w1(False)), ("W1 한 줄형 · 어두운", w1(True)),
             ("W2 두 줄형 · 밝은", w2(False)), ("W2 두 줄형 · 어두운", w2(True)),
             ("W3 '커머스'만 · 핑크 글자", w3(INK, PINK)), ("W3 '커머스'만 · 핑크 배경", w3(PINK, INK))]
    for nm, im in items:
        key = nm.split(" ")[0] + "-" + nm.split("· ")[1].replace(" ", "")
        im.save(os.path.join(HERE, f"v9-square-{key}.png"))
    pad = 40
    W = pad * 2 + 500 * 2 + 30
    board = Image.new("RGB", (W, 4000), WHITE)
    bd = ImageDraw.Draw(board)
    big = ImageFont.truetype(BLACK_F, 34)
    sub = ImageFont.truetype(MED_F, 18)
    y = pad
    bd.text((pad, y), "500×500 원본 크기 (쇼핑백 없는 워드마크)", font=big, fill=INK)
    y += 60
    for k, (nm, im) in enumerate(items):
        c, r = k % 2, k // 2
        x = pad + c * 530
        yy = y + r * 560
        bd.text((x, yy), nm, font=sub, fill=(110, 110, 110))
        board.paste(im, (x, yy + 30))
        bd.rectangle([x, yy + 30, x + 499, yy + 529], outline=(225, 225, 225))
    y += 3 * 560 + 10
    bd.text((pad, y), "화면에 줄어들어 보이는 크기 (160 · 100 · 52 · 36px)", font=big, fill=INK)
    y += 66
    for k, (nm, im) in enumerate(items):
        yy = y + k * 190
        bd.text((pad, yy + 70), nm, font=sub, fill=(110, 110, 110))
        cx = pad + 260
        for sz in [160, 100, 52, 36]:
            ci, mk = circle(im, sz)
            board.paste(ci, (cx, yy + (160 - sz) // 2), mk)
            cx += sz + 40
    y += len(items) * 190
    board.crop((0, 0, W, y)).save(os.path.join(HERE, "v9-square-wordmark-compare.png"))
    print("ok")


if __name__ == "__main__":
    main()
