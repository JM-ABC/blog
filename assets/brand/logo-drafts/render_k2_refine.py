"""K-2 다듬기: 정렬·간격·박스 여백·막대 모서리 보정 + 블러(글로우) 비교안."""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import render_logos as R
import render_logos_round4 as K

S = R.S  # round4에서 6으로 설정됨
THREE = [R.CORAL, R.PINK, R.ORCHID]
WHITE = (255, 255, 255)
FS, TR = 84, -4


def glyph_v(f, text):
    """기준선 기준 실제 글자 윗변·아랫변 (위는 음수)."""
    _, t, _, b = f.getbbox(text, anchor="ls")
    return t, b


def put(d, x, base, text, f, fill):
    for ch in text:
        d.text((x, base), ch, font=f, fill=fill, anchor="ls")
        x += f.getlength(ch) + TR * S


def bars_layer(size, x, bottom, heights, bw, gap, radius, colors=THREE):
    lay = Image.new("RGBA", size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for i, (h, c) in enumerate(zip(heights, colors)):
        bx = x + i * (bw + gap)
        d.rounded_rectangle([bx, bottom - h, bx + bw, bottom], radius=radius, fill=c)
        d.rectangle([bx, bottom - radius, bx + bw, bottom], fill=c)  # 아래 모서리는 각지게
    return lay


def full_bars_layer(size, x, bottom, width, n, max_h, gap, radius):
    """첫 줄 폭 전체에 걸친 막대 n개, 왼쪽 낮고 오른쪽 높게, 색은 그라데이션."""
    m = Image.new("L", size, 0)
    d = ImageDraw.Draw(m)
    bw = (width - gap * (n - 1)) / n
    for i in range(n):
        h = max_h * (0.3 + 0.7 * i / (n - 1))
        bx = x + i * (bw + gap)
        d.rounded_rectangle([bx, bottom - h, bx + bw, bottom], radius=radius, fill=255)
        d.rectangle([bx, bottom - radius, bx + bw, bottom], fill=255)
    rgb = Image.new("RGB", size)
    R.fill_rect(rgb, [x, bottom - max_h, x + width, bottom], THREE)
    lay = Image.new("RGBA", size, (0, 0, 0, 0))
    lay.paste(rgb, (0, 0), m)
    return lay


def refined(glow=False, fg=WHITE, bubble=False, bars_pos="left", solid=None):
    """solid: 색을 주면 박스·막대를 그라데이션 대신 그 단색으로 (반전 버전용)."""
    img = Image.new("RGBA", (600 * S, 600 * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    f = R.font(FS)
    x = 50 * S
    w1 = R.text_width("커머스의", f, TR)
    gap = 18 * S                       # 막대-글자-박스 사이 간격을 하나로 통일
    # 막대: 글자 폭의 약 40%, 높이 비율 1 : 1.7 : 2.4 (첫 막대가 네모처럼 보이지 않게 납작하게)
    bw, bg = 26 * S, 9 * S
    unit = 22 * S
    heights = [unit, unit * 1.7, unit * 2.4] if bars_pos != "none" else [0, 0, 0]
    y_top = 50 * S
    bars_bottom = y_top + heights[-1]
    t1, b1 = glyph_v(f, "커머스의")
    base1 = bars_bottom + gap - t1
    put(d, x, base1, "커머스의", f, fg)
    # 하이라이트 박스: 폭을 첫 줄과 똑같이, 위아래 여백 동일, 글자는 가운데
    t2, b2 = glyph_v(f, "모든 것")
    pad_v = 16 * S
    box_top = base1 + b1 + gap
    box_bot = box_top + pad_v * 2 + (b2 - t2)
    box = [x, box_top, x + w1, box_bot]
    lay = Image.new("RGB", img.size)
    R.fill_rect(lay, box, THREE)
    m = Image.new("L", img.size, 0)
    md = ImageDraw.Draw(m)
    if bubble:  # 오픈채팅용: 둥근 박스 + 말풍선 꼬리
        md.rounded_rectangle([round(v) for v in box], radius=14 * S, fill=255)
        md.polygon([(x + 26 * S, box_bot - S), (x + 62 * S, box_bot - S),
                    (x + 26 * S, box_bot + 24 * S)], fill=255)
        R.fill_rect(lay, [x, box_top, x + w1, box_bot + 24 * S], THREE)
    else:
        md.rectangle([round(v) for v in box], fill=255)
    if solid:
        lay = Image.new("RGB", img.size, solid)
    img.paste(lay, (0, 0), m)
    w2 = R.text_width("모든 것", f, TR)
    put(d, x + (w1 - w2) / 2, box_top + pad_v - t2, "모든 것", f, WHITE)

    group = 3 * bw + 2 * bg
    if bars_pos == "none":
        return img
    if bars_pos == "full":
        bars = full_bars_layer(img.size, x, bars_bottom, w1, 7, heights[-1], bg, 5 * S)
    else:
        bx = {"left": x, "center": x + (w1 - group) / 2, "right": x + w1 - group}[bars_pos]
        colors = [solid] * 3 if solid else THREE
        bars = bars_layer(img.size, bx, bars_bottom, heights, bw, bg, 5 * S, colors)
    if glow:
        halo = bars.filter(ImageFilter.GaussianBlur(14 * S))
        halo.putalpha(halo.getchannel("A").point(lambda a: int(a * 0.8)))
        img = Image.alpha_composite(halo, img)
    img = Image.alpha_composite(img, bars)
    return img


if __name__ == "__main__":
    items = [
        ("기존 K-2", K.fit(K.k2())),
        ("다듬은 K-2", K.fit(refined())),
        ("다듬은 K-2 + 블러", K.fit(refined(glow=True))),
    ]
    items[1][1].save(os.path.join(R.HERE, "logo-2k2-refined.png"))
    items[2][1].save(os.path.join(R.HERE, "logo-2k2-refined-glow.png"))
    col, pad = 420, 40
    sizes = [380, 64, 36]
    lab = ImageFont.truetype(R.FONT_FALLBACK, 24)
    W = pad * 2 + col * len(items)
    H = pad + 44 + sum(s + 30 for s in sizes)
    sheet = Image.new("RGB", (W, H), "#FFFFFF")
    sd = ImageDraw.Draw(sheet)
    for i, (name, img) in enumerate(items):
        cx = pad + col * i
        sd.text((cx, pad), name, font=lab, fill="#111111")
        y = pad + 44
        for s in sizes:
            sheet.paste(img.resize((s, s), Image.LANCZOS), (cx + (380 - s) // 2, y), K.circ(s))
            y += s + 30
    sheet.save(os.path.join(R.HERE, "logo-compare-k2-refine.png"))
    print("done")
