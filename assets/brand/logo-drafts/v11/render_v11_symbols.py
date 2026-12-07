"""마침표 자리에 커머스·데이터 미니 기호 (라즈베리 단색, 마침표와 비슷한 존재감)
S1 막대 3개 / S2 파이 조각 점 / S3 스파크라인 / S4 바코드 / S5 상승 화살표
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont
import render_v11 as r
from render_v11 import v9, F, S, INK, PAPER, WHITE, BLACK_F, SEMI_F, MED_F, REG_F, RASP, SIZE

HERE = os.path.dirname(os.path.abspath(__file__))
U = SIZE * 0.085 * 1.5  # 마침표 1.5배 반지름 = 기준 단위


def P(v):
    return [c * S for c in v]


def sym_bars(d, x, base):
    w, g = U * 0.62, U * 0.32
    for i, h in enumerate([0.9, 1.55, 2.3]):
        x0 = x + i * (w + g)
        d.rectangle(P([x0, base - U * h, x0 + w, base]), fill=RASP)
    return 3 * w + 2 * g


def sym_pie(d, x, base):
    rr = U * 1.05
    cx, cy = x + rr, base - rr
    d.pieslice(P([cx - rr, cy - rr, cx + rr, cy + rr]), -90 + 0, -90 + 270, fill=RASP)
    return 2 * rr


def sym_spark(d, x, base):
    pts = [(0, 0.5), (1, 1.3), (2, 0.9), (3, 2.2)]
    sx, sy = U * 0.95, U
    xy = [(x + px * sx, base - U * 0.35 - py * sy) for px, py in pts]
    d.line([(a * S, b * S) for a, b in xy], fill=RASP, width=int(U * 0.36 * S), joint="curve")
    for i, (a, b) in enumerate(xy):
        rr = U * (0.42 if i == len(xy) - 1 else 0.2)
        d.ellipse(P([a - rr, b - rr, a + rr, b + rr]), fill=RASP)
    return 3 * sx + U * 0.42


def sym_barcode(d, x, base):
    ws = [0.28, 0.14, 0.42, 0.14, 0.28, 0.14, 0.14]
    gaps = [0.2, 0.2, 0.2, 0.2, 0.2, 0.2]
    h = U * 2.2
    cx = x
    for i, w in enumerate(ws):
        d.rectangle(P([cx, base - h, cx + U * w, base]), fill=RASP)
        cx += U * w + (U * gaps[i] if i < len(gaps) else 0)
    return cx - x


def sym_arrow(d, x, base):
    s = U * 2.2
    th = U * 0.42
    x0, y0, x1, y1 = x, base, x + s, base - s
    d.line(P([x0 + th / 2, y0 - th / 2, x1 - th * 0.6, y1 + th * 0.6]), fill=RASP, width=int(th * S))
    d.polygon(P([x1 + th * 0.2, y1 - th * 0.2, x1 - s * 0.55, y1, x1, y1 + s * 0.55]), fill=RASP)
    return s


SYMBOLS = [
    ("bars", "S1 막대 3개", "데이터·성장. 마침표처럼 글자 끝 바닥에", sym_bars),
    ("pie", "S2 파이 조각 점", "마침표인데 한 조각이 비어 있음. 점유율·분석", sym_pie),
    ("spark", "S3 스파크라인", "점 4개를 이은 작은 그래프. 흐름·추세", sym_spark),
    ("barcode", "S4 바코드", "상품(커머스) + 데이터를 동시에", sym_barcode),
    ("arrow", "S5 상승 화살표", "가장 직관적. 다만 주식·투자 느낌도", sym_arrow),
]


def draw(dark, fn):
    bg, fg = (INK, PAPER) if dark else (PAPER, INK)
    sub = (170, 165, 157) if dark else (120, 115, 108)
    im, d = v9.canvas(500, 500, bg)
    fb, fr = F(BLACK_F, SIZE), F(REG_F, SIZE)
    a, b = fb.getlength("커머스") / S, fr.getlength("의 모든 것") / S
    tmp = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    sw = fn(tmp, 0, 0)
    gap = U * 0.9
    x = 250 - (a + b + gap + sw) / 2
    base = 262
    d.text((x * S, base * S), "커머스", font=fb, fill=fg, anchor="ls")
    d.text(((x + a) * S, base * S), "의 모든 것", font=fr, fill=fg, anchor="ls")
    fn(d, x + a + b + gap, base)
    fe = F(SEMI_F, SIZE * 0.24)
    tr = SIZE * 0.085
    s = "COMMERCE INSIGHT"
    we = sum(fe.getlength(c) / S + tr for c in s) - tr
    ex = 250 - we / 2
    for c in s:
        d.text((ex * S, (base + SIZE * 0.58) * S), c, font=fe, fill=sub, anchor="lm")
        ex += fe.getlength(c) / S + tr
    return v9.down(im), x + a + b + gap, sw


def main():
    pad, t = 40, 300
    W = pad * 2 + 2 * (t + 20) + 260
    rowh = 40 + t + 30
    board = Image.new("RGB", (W, pad + rowh * len(SYMBOLS) + 10), WHITE)
    bd = ImageDraw.Draw(board)
    lab = ImageFont.truetype(BLACK_F, 26)
    sm = ImageFont.truetype(MED_F, 16)
    for i, (key, name, note, fn) in enumerate(SYMBOLS):
        y = pad + i * rowh
        bd.text((pad, y), name, font=lab, fill=INK)
        bd.text((pad + 230, y + 6), note, font=sm, fill=(120, 120, 120))
        light, sx, sw = draw(False, fn)
        dark, _, _ = draw(True, fn)
        light.save(os.path.join(HERE, f"v11-sym-{key}-light.png"))
        dark.save(os.path.join(HERE, f"v11-sym-{key}-dark.png"))
        board.paste(light.resize((t, t), Image.LANCZOS), (pad, y + 40))
        bd.rectangle([pad, y + 40, pad + t - 1, y + 40 + t - 1], outline=(225, 225, 225))
        board.paste(dark.resize((t, t), Image.LANCZOS), (pad + t + 20, y + 40))
        ix = pad + 2 * (t + 20) + 10
        ci, mk = r.circle(light, 90)
        board.paste(ci, (ix, y + 50), mk)
        ci, mk = r.circle(dark, 90)
        board.paste(ci, (ix + 110, y + 50), mk)
        crop = light.crop((int(sx - 70), 200, int(sx + sw + 20), 270))
        crop = crop.resize((int(crop.width * 2), int(crop.height * 2)), Image.LANCZOS)
        board.paste(crop, (ix, y + 170))
        bd.text((ix, y + 170 + crop.height + 4), "기호 확대", font=sm, fill=(150, 150, 150))
    board.save(os.path.join(HERE, "v11-symbols-compare.png"))
    print("ok")


if __name__ == "__main__":
    main()
