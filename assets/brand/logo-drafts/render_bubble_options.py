"""말풍선 계열 후보 3개."""
import math
import os
from PIL import Image, ImageDraw, ImageFont
import render_logos as R
import render_logos_round4 as K
from render_k2_refine import refined, bars_layer
from render_final_lineup import kfont, width, put, grad_fill, fit_on, INK, WHITE, THREE


def whole_bubble():
    """두 줄 전체를 감싼 큰 말풍선 + 안쪽 오른쪽 위 흰 막대."""
    big = 3000
    img = Image.new("RGBA", (big, big), (0, 0, 0, 0))
    f = kfont(300)
    tr = -14
    w1 = width("커머스의", f, tr)
    asc_t, _, _, b = f.getbbox("커머스의", anchor="ls")[1], 0, 0, f.getbbox("커머스의", anchor="ls")[3]
    lh = 340
    pad_x, pad_top, pad_bot = 150, 130, 150
    bars_h = 150
    x0, y0 = 600, 600
    x1 = x0 + pad_x * 2 + w1
    base1 = y0 + pad_top + bars_h + 60 - asc_t
    base2 = base1 + lh
    y1 = base2 + pad_bot
    m = Image.new("L", (big, big), 0)
    md = ImageDraw.Draw(m)
    md.rounded_rectangle([x0, y0, x1, y1], radius=110, fill=255)
    md.polygon([(x0 + 150, y1 - 5), (x0 + 330, y1 - 5), (x0 + 150, y1 + 170)], fill=255)
    grad_fill(img, m, [x0, y0, x1, y1 + 170])
    d = ImageDraw.Draw(img)
    tx = x0 + pad_x
    put(d, tx, base1, "커머스의", f, WHITE, tr)
    put(d, tx, base2, "모든 것", f, WHITE, tr)
    # 오른쪽 위 막대 (흰색)
    bw, gap = 62, 26
    heights = [bars_h * 0.42, bars_h * 0.71, bars_h]
    bx = x1 - pad_x - (3 * bw + 2 * gap)
    bars = bars_layer((big, big), bx, y0 + pad_top + bars_h, heights, bw, gap, 14, [WHITE] * 3)
    img = Image.alpha_composite(img, bars)
    return fit_on(img, INK, 0.80)


OPTIONS = [
    ("L1", "말풍선", "2-L 다듬은 버전, 대화하는 채널", lambda: K.fit(refined(bars_pos="none", bubble=True))),
    ("L2", "막대 + 말풍선", "성장 의미와 대화 느낌 둘 다", lambda: K.fit(refined(bars_pos="right", bubble=True))),
    ("L3", "통 말풍선", "채팅 아이콘처럼, 작아도 가장 잘 보임", whole_bubble),
]

if __name__ == "__main__":
    col, pad, sizes = 340, 40, [300, 64, 36]
    lab = ImageFont.truetype(R.FONT_FALLBACK, 24)
    sub = ImageFont.truetype(r"C:\Windows\Fonts\malgun.ttf", 16)
    W = pad * 2 + col * len(OPTIONS)
    H = pad + 80 + sum(s + 24 for s in sizes) + 20
    sheet = Image.new("RGB", (W, H), "#FFFFFF")
    d = ImageDraw.Draw(sheet)
    for i, (key, name, note, fn) in enumerate(OPTIONS):
        img = fn()
        img.save(os.path.join(R.HERE, f"final-{key}.png"))
        cx = pad + col * i
        d.text((cx, pad), f"{key}. {name}", font=lab, fill="#111111")
        d.text((cx, pad + 34), note, font=sub, fill="#666666")
        y = pad + 80
        for s in sizes:
            sheet.paste(img.resize((s, s), Image.LANCZOS), (cx + (300 - s) // 2, y), K.circ(s))
            y += s + 24
    sheet.save(os.path.join(R.HERE, "logo-bubble-options.png"))
    print("done")
