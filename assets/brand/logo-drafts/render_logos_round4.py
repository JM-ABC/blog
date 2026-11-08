"""로고 시안 4차: 2-B(네모)·2-K(막대)를 작은 크기에서도 보이게 키운 변형.

각 시안을 원 안 안전영역에 맞춰 배치하고 160/64/36px 원형 미리보기로 비교한다.
"""
import os
from PIL import Image, ImageDraw, ImageFont
import render_logos as R

R.S = 6
S = R.S
HERE = R.HERE
THREE = [R.CORAL, R.PINK, R.ORCHID]
WHITE = (255, 255, 255)
BG = (0x11, 0x11, 0x11)
FS, TR = 84, -4
LH = FS * 1.08


def base_canvas():
    img = Image.new("RGBA", (600 * S, 600 * S), (0, 0, 0, 0))
    return img, ImageDraw.Draw(img)


def baseline(top, f, lh):
    asc, desc = f.getmetrics()
    return top + (lh * S - (asc + desc)) / 2 + asc


def cap_top(f, base):
    """'모' 글자 윗변 y 좌표 (막대·네모 높이 맞춤용)."""
    return base + f.getbbox("모", anchor="ls")[1]


def two_lines(d, x, y, f, lh=LH):
    R.draw_text(d, x, y, "커머스의", f, WHITE, TR, lh)
    R.draw_text(d, x, y + lh * S, "모든 것", f, WHITE, TR, lh)


def rect(d, box, color):
    d.rectangle([round(v) for v in box], fill=color)


def k1():
    """막대를 '모든 것' 오른쪽 빈자리에, 글자 높이에 맞춰 크게."""
    img, d = base_canvas()
    f = R.font(FS)
    x, y = 50 * S, 50 * S
    two_lines(d, x, y, f)
    right = x + R.text_width("커머스의", f, TR)
    start = x + R.text_width("모든 것", f, TR) + 16 * S
    b = baseline(y + LH * S, f, LH)
    top = cap_top(f, b)
    gap = 7 * S
    bw = (right - start - 2 * gap) / 3
    full = b - top
    for i, (r, c) in enumerate(zip((0.42, 0.7, 1.0), THREE)):
        bx = start + i * (bw + gap)
        rect(d, [bx, b - full * r, bx + bw, b], c)
    return img


def k2():
    """막대(위) + 하이라이트(아래): 2-A와 2-K 합체."""
    img, d = base_canvas()
    f = R.font(FS)
    lh = FS * 1.05
    x, y = 50 * S, 50 * S
    bars, bw, gap = (24, 38, 52), 26, 8
    bb = y + bars[-1] * S
    for i, (h, c) in enumerate(zip(bars, THREE)):
        bx = x + i * (bw + gap) * S
        rect(d, [bx, bb - h * S, bx + bw * S, bb], c)
    y = bb + 14 * S
    R.draw_text(d, x, y, "커머스의", f, WHITE, TR, lh)
    y2 = y + (lh + 10) * S
    w2 = R.text_width("모든 것", f, TR) + 28 * S
    tmp = Image.new("RGB", img.size)
    R.fill_rect(tmp, [x, y2, x + w2, y2 + (lh + 10) * S], [R.CORAL, R.PINK, R.ORCHID])
    m = Image.new("L", img.size, 0)
    ImageDraw.Draw(m).rectangle([x, y2, x + w2, y2 + (lh + 10) * S], fill=255)
    img.paste(tmp, (0, 0), m)
    R.draw_text(d, x + 12 * S, y2 + 2 * S, "모든 것", f, WHITE, TR, lh)
    return img


def b1():
    """2-B 그대로, 네모만 크게 (영문 문구 삭제)."""
    img, d = base_canvas()
    f = R.font(FS)
    x, y = 50 * S, 50 * S
    sq, gap = 44, 12
    for i, c in enumerate(THREE):
        sx = x + i * (sq + gap) * S
        rect(d, [sx, y, sx + sq * S, y + sq * S], c)
    two_lines(d, x, y + (sq + 16) * S, f)
    return img


def b2():
    """네모 세 개를 세로로 쌓아 두 줄 왼쪽에 기둥처럼."""
    img, d = base_canvas()
    f = R.font(FS)
    x, y = 50 * S, 50 * S
    top = cap_top(f, baseline(y, f, LH))
    bottom = baseline(y + LH * S, f, LH)
    gap = 8 * S
    sq = (bottom - top - 2 * gap) / 3
    for i, c in enumerate(THREE):
        sy = top + i * (sq + gap)
        rect(d, [x, sy, x + sq, sy + sq], c)
    two_lines(d, x + sq + 18 * S, y, f)
    return img


def b3():
    """네모 세 개를 '모든 것' 오른쪽 빈자리에 (K1의 네모 버전)."""
    img, d = base_canvas()
    f = R.font(FS)
    x, y = 50 * S, 50 * S
    two_lines(d, x, y, f)
    right = x + R.text_width("커머스의", f, TR)
    start = x + R.text_width("모든 것", f, TR) + 16 * S
    b = baseline(y + LH * S, f, LH)
    gap = 7 * S
    sq = (right - start - 2 * gap) / 3
    for i, c in enumerate(THREE):
        sx = start + i * (sq + gap)
        rect(d, [sx, b - sq, sx + sq, b], c)
    return img


def fit(mark, size=1000, ratio=0.80):
    mark = mark.crop(mark.getbbox())
    w, h = mark.size
    k = ratio * size / (w ** 2 + h ** 2) ** 0.5
    mark = mark.resize((round(w * k), round(h * k)), Image.LANCZOS)
    out = Image.new("RGB", (size, size), BG)
    out.paste(mark, ((size - mark.width) // 2, (size - mark.height) // 2), mark)
    return out


def circ(size):
    m = Image.new("L", (size * 4, size * 4), 0)
    ImageDraw.Draw(m).ellipse([0, 0, size * 4 - 1, size * 4 - 1], fill=255)
    return m.resize((size, size), Image.LANCZOS)


CANDS = [
    ("2k1", "K-1. 막대를 옆으로", k1),
    ("2k2", "K-2. 막대+하이라이트", k2),
    ("2b1", "B-1. 네모 크게", b1),
    ("2b2", "B-2. 세로 네모", b2),
    ("2b3", "B-3. 네모를 옆으로", b3),
]

if __name__ == "__main__":
    imgs = []
    for key, name, fn in CANDS:
        img = fit(fn())
        img.save(os.path.join(HERE, f"logo-{key}.png"))
        imgs.append((name, img))
    col, pad = 280, 40
    sizes = [240, 64, 36]
    lab = ImageFont.truetype(R.FONT_FALLBACK, 22)
    W = pad * 2 + col * len(imgs)
    H = pad + 40 + sum(s + 30 for s in sizes) + 20
    sheet = Image.new("RGB", (W, H), "#FFFFFF")
    d = ImageDraw.Draw(sheet)
    for i, (name, img) in enumerate(imgs):
        cx = pad + col * i
        d.text((cx, pad), name, font=lab, fill="#111111")
        y = pad + 40
        for s in sizes:
            sheet.paste(img.resize((s, s), Image.LANCZOS), (cx + (240 - s) // 2, y), circ(s))
            y += s + 30
    sheet.save(os.path.join(HERE, "logo-compare-round4.png"))
    print("done")
