"""두 줄형: 같은 크기(굵기로 강조) vs '커머스' 크게"""
import os
from PIL import Image, ImageDraw, ImageFont
import render_v12 as r
from render_v12 import v9, F, S, THEMES, BLACK_F, REG_F, MED_F, WHITE, INK

HERE = os.path.dirname(os.path.abspath(__file__))


def big_commerce(theme, ratio):
    th = THEMES[theme]
    im, d = v9.canvas(500, 500, th["bg"])
    big = 120
    while F(BLACK_F, big + 1).getlength("커머스") / S <= 320:
        big += 1
    small = big * ratio
    fb, fr = F(BLACK_F, big), F(REG_F, small)
    u = small * 0.13
    sw, _ = r.spark_size(u)
    a = fb.getlength("커머스") / S
    w2 = fr.getlength("의 모든 것") / S
    base1 = 250 - 10
    base2 = base1 + small * 1.25
    d.text(((250 - a / 2) * S, base1 * S), "커머스", font=fb, fill=th["fg"], anchor="ls")
    x2 = 250 - (w2 + u * 0.9 + sw) / 2
    d.text((x2 * S, base2 * S), "의 모든 것", font=fr, fill=th["fg"], anchor="ls")
    r.spark(d, x2 + w2 + u * 0.9, base2, u)
    r.english(d, 250, base2 + small * 0.62, small * 0.24, th["sub"])
    return v9.down(im)


def main():
    items = [("A. 같은 크기 (지금)", r.square_two("light"), r.square_two("dark")),
             ("B. '커머스' 크게 (의 모든 것 = 55%)", big_commerce("light", 0.55), big_commerce("dark", 0.55))]
    pad, t = 40, 340
    W = pad * 2 + 2 * (t + 20) + 260
    board = Image.new("RGB", (W, pad + 2 * (t + 70)), WHITE)
    bd = ImageDraw.Draw(board)
    lab = ImageFont.truetype(BLACK_F, 28)
    y = pad
    for name, l, dk in items:
        bd.text((pad, y), name, font=lab, fill=INK)
        for j, im in enumerate([l, dk]):
            board.paste(im.resize((t, t), Image.LANCZOS), (pad + j * (t + 20), y + 46))
            bd.rectangle([pad + j * (t + 20), y + 46, pad + j * (t + 20) + t - 1, y + 46 + t - 1], outline=(225, 225, 225))
            cx = pad + 2 * (t + 20) + 10
            for sz in [90, 52]:
                ci, mk = r.circle(im, sz)
                board.paste(ci, (cx, y + 70 + j * 120 + (90 - sz) // 2), mk)
                cx += sz + 20
        if name.startswith("B"):
            l.save(os.path.join(HERE, "v12-profile-bigcommerce-light.png"))
            dk.save(os.path.join(HERE, "v12-profile-bigcommerce-dark.png"))
        y += t + 70
    board.save(os.path.join(HERE, "v12-size-compare.png"))
    print("ok")


main()
