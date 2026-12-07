"""v11 포인트 강도 비교: 마침표 / '스' 가로획을 1x · 1.5x · 2x로"""
import os
from PIL import Image, ImageDraw, ImageFont
import render_v11 as r
from render_v11 import v9, F, S, INK, PAPER, WHITE, BLACK_F, SEMI_F, MED_F, REG_F, RASP, SIZE

HERE = os.path.dirname(os.path.abspath(__file__))


def draw(dark, accent, k):
    bg, fg = (INK, PAPER) if dark else (PAPER, INK)
    sub = (170, 165, 157) if dark else (120, 115, 108)
    im, d = v9.canvas(500, 500, bg)
    fb, fr = F(BLACK_F, SIZE), F(REG_F, SIZE)
    a, b = fb.getlength("커머스") / S, fr.getlength("의 모든 것") / S
    x = 250 - (a + b) / 2
    base = 262
    d.text((x * S, base * S), "커머스", font=fb, fill=fg, anchor="ls")
    d.text(((x + a) * S, base * S), "의 모든 것", font=fr, fill=fg, anchor="ls")
    if accent == "bar":
        xs = x + fb.getlength("커머") / S
        m = Image.new("L", im.size, 0)
        ImageDraw.Draw(m).text((xs * S, base * S), "스", font=fb, fill=255, anchor="ls")
        x0, y0, x1, y1 = m.getbbox()
        px = m.load()
        rows = []
        for yy in range(y1 - 1, y0, -1):
            if sum(1 for xx in range(x0, x1, 2) if px[xx, yy] > 128) * 2 > (x1 - x0) * 0.7:
                rows.append(yy)
            elif rows:
                break
        top, bot = min(rows), max(rows)
        h = bot - top + 1
        d.rectangle([x0 - 2, top - 1, x1 + 2, bot + 1], fill=bg)
        nh = h * k
        d.rectangle([x0, top, x1, top + nh], fill=RASP)
    if accent == "period":
        rr = SIZE * 0.085 * k
        cx = x + a + b + SIZE * 0.085 * 1.6 + (rr - SIZE * 0.085)
        d.ellipse([(cx - rr) * S, (base - 2 * rr) * S, (cx + rr) * S, base * S], fill=RASP)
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
    pad, t = 40, 300
    rows = [("period", "① 마침표"), ("bar", "③ '스' 가로획")]
    ks = [1.0, 1.5, 2.0]
    W = pad * 2 + 3 * (t + 20)
    H = pad + len(rows) * 2 * (t + 60 + 110) + 20
    board = Image.new("RGB", (W, H), WHITE)
    bd = ImageDraw.Draw(board)
    lab = ImageFont.truetype(BLACK_F, 26)
    sm = ImageFont.truetype(MED_F, 16)
    y = pad
    for key, name in rows:
        for dark in [False, True]:
            bd.text((pad, y), f"{name} · {'어두운' if dark else '밝은'}", font=lab, fill=INK)
            for j, k in enumerate(ks):
                img = draw(dark, key, k)
                img.save(os.path.join(HERE, f"v11-{key}-{'dark' if dark else 'light'}-x{k}.png"))
                x = pad + j * (t + 20)
                bd.text((x, y + 38), f"{k}배" if k != 1.0 else "지금 크기", font=sm, fill=(120, 120, 120))
                board.paste(img.resize((t, t), Image.LANCZOS), (x, y + 60))
                bd.rectangle([x, y + 60, x + t - 1, y + 60 + t - 1], outline=(225, 225, 225))
                ci, mk = r.circle(img, 90)
                board.paste(ci, (x + t // 2 - 45, y + 60 + t + 10), mk)
            y += t + 60 + 110
    board.save(os.path.join(HERE, "v11-accent-scale.png"))
    print("ok")


if __name__ == "__main__":
    main()
