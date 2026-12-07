"""최종 후보 3종(막대·바코드·스파크라인) 크기 비교. 막대 1.0/1.4/1.8배, 나머지 1.4배"""
import os
from PIL import Image, ImageDraw, ImageFont
import render_v11 as r
import render_v11_symbols as sy
from render_v11 import v9, S, WHITE, INK, BLACK_F, MED_F

HERE = os.path.dirname(os.path.abspath(__file__))
BASE_U = sy.U


def render(fn, k, dark):
    sy.U = BASE_U * k
    img, sx, sw = sy.draw(dark, fn)
    sy.U = BASE_U
    return img, sx, sw


ITEMS = [
    ("bars", "막대 · 지금 크기", sy.sym_bars, 1.0),
    ("bars", "막대 · 1.4배", sy.sym_bars, 1.4),
    ("bars", "막대 · 1.8배", sy.sym_bars, 1.8),
    ("barcode", "바코드 · 1.4배", sy.sym_barcode, 1.4),
    ("spark", "스파크라인 · 1.4배", sy.sym_spark, 1.4),
]


def main():
    pad, t = 40, 300
    W = pad * 2 + 2 * (t + 20) + 230
    rowh = 40 + t + 24
    board = Image.new("RGB", (W, pad + rowh * len(ITEMS)), WHITE)
    bd = ImageDraw.Draw(board)
    lab = ImageFont.truetype(BLACK_F, 26)
    for i, (key, name, fn, k) in enumerate(ITEMS):
        y = pad + i * rowh
        bd.text((pad, y), name, font=lab, fill=INK)
        light, _, _ = render(fn, k, False)
        dark, _, _ = render(fn, k, True)
        light.save(os.path.join(HERE, f"v11-final-{key}-x{k}-light.png"))
        dark.save(os.path.join(HERE, f"v11-final-{key}-x{k}-dark.png"))
        board.paste(light.resize((t, t), Image.LANCZOS), (pad, y + 40))
        bd.rectangle([pad, y + 40, pad + t - 1, y + 40 + t - 1], outline=(225, 225, 225))
        board.paste(dark.resize((t, t), Image.LANCZOS), (pad + t + 20, y + 40))
        ix = pad + 2 * (t + 20) + 10
        for j, src in enumerate([light, dark]):
            ci, mk = r.circle(src, 90)
            board.paste(ci, (ix + j * 105, y + 90), mk)
    board.save(os.path.join(HERE, "v11-final3-compare.png"))
    print("ok")


if __name__ == "__main__":
    main()
