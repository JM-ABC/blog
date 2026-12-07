"""B1 + '커머스' 핑크, 500x500 정사각 업로드용 (블로그 프로필 등)
S1 쌓은형(백 위 + 글씨 아래), S2 심볼만. 밝은/어두운 배경, 줄였을 때 크기 비교
"""
import os

from PIL import Image, ImageDraw, ImageFont

import render_v9 as v9
from render_v9 import F, R, S, INK, PAPER, PINK, WHITE, BLACK_F, LIGHT_F, SEMI_F, MED_F

HERE = os.path.dirname(os.path.abspath(__file__))
SZ = 500


def square_stacked(dark):
    bg, fg = (INK, PAPER) if dark else (PAPER, INK)
    sub = (165, 160, 152) if dark else (125, 120, 112)
    im, d = v9.canvas(SZ, SZ, bg)
    bw = 150
    v9.bag_taper(d, 250 - bw / 2, 78, bw, fg, bg)
    size = 54
    fb, fl = F(BLACK_F, size), F(LIGHT_F, size)
    w = (fb.getlength("커머스") + fl.getlength("의 모든 것")) / S
    x = 250 - w / 2
    y = 345
    w1 = fb.getlength("커머스") / S
    d.text((x * S, y * S), "커머스", font=fb, fill=PINK, anchor="ls")
    d.text(((x + w1) * S, y * S), "의 모든 것", font=fl, fill=fg, anchor="ls")
    fe = F(SEMI_F, 17)
    tr = 5.5
    s = "COMMERCE INSIGHT"
    we = sum(fe.getlength(c) / S + tr for c in s) - tr
    ex = 250 - we / 2
    for c in s:
        d.text((ex * S, (y + 40) * S), c, font=fe, fill=sub, anchor="lm")
        ex += fe.getlength(c) / S + tr
    return v9.down(im)


def square_icon(dark):
    bg, fg = (INK, PAPER) if dark else (PAPER, INK)
    im, d = v9.canvas(SZ, SZ, bg)
    bw = 230
    v9.bag_taper(d, 250 - bw / 2, 250 - v9.bag_bbox_h(bw) / 2 - 6, bw, fg, bg)
    return v9.down(im)


def circle(img, sz):
    mk = Image.new("L", (sz * 4, sz * 4), 0)
    ImageDraw.Draw(mk).ellipse([0, 0, sz * 4, sz * 4], fill=255)
    return img.resize((sz, sz), Image.LANCZOS), mk.resize((sz, sz), Image.LANCZOS)


def main():
    items = [("S1 쌓은형 · 밝은", square_stacked(False)), ("S1 쌓은형 · 어두운", square_stacked(True)),
             ("S2 심볼만 · 밝은", square_icon(False)), ("S2 심볼만 · 어두운", square_icon(True))]
    for nm, im in items:
        key = nm.replace(" · ", "-").replace(" ", "")
        im.save(os.path.join(HERE, f"v9-square-{key}.png"))
    pad = 40
    W = pad * 2 + 500 * 2 + 30
    board = Image.new("RGB", (W, 2400), WHITE)
    bd = ImageDraw.Draw(board)
    big = ImageFont.truetype(BLACK_F, 34)
    sub = ImageFont.truetype(MED_F, 18)
    y = pad
    bd.text((pad, y), "500×500 원본 크기", font=big, fill=INK)
    y += 60
    for k, (nm, im) in enumerate(items):
        c, r = k % 2, k // 2
        x = pad + c * 530
        yy = y + r * 560
        bd.text((x, yy), nm, font=sub, fill=(110, 110, 110))
        board.paste(im, (x, yy + 30))
        bd.rectangle([x, yy + 30, x + 499, yy + 529], outline=(225, 225, 225))
    y += 2 * 560 + 10
    bd.text((pad, y), "화면에 줄어들어 보이는 크기 (동그라미로 잘린 상태: 160 · 100 · 52 · 36px)", font=big, fill=INK)
    y += 66
    for k, (nm, im) in enumerate(items):
        x = pad
        yy = y + k * 190
        bd.text((x, yy + 70), nm, font=sub, fill=(110, 110, 110))
        cx = x + 230
        for sz in [160, 100, 52, 36]:
            ci, mk = circle(im, sz)
            board.paste(ci, (cx, yy + (160 - sz) // 2), mk)
            cx += sz + 40
    y += 4 * 190
    board = board.crop((0, 0, W, y))
    board.save(os.path.join(HERE, "v9-square-compare.png"))
    print("ok", board.size)


if __name__ == "__main__":
    main()
