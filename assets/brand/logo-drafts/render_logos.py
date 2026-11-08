"""로고 시안(2번 계열) PNG 렌더링. 1000x1000 정사각형 + 비교용 시트.

포인트 색은 기존 로고(핑크·코랄·오키드)에서 추출한 값을 쓴다.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_VF = r"C:\Windows\Fonts\NotoSansKR-VF.ttf"
FONT_FALLBACK = r"C:\Windows\Fonts\malgunbd.ttf"

S = 2  # 500px 설계 기준을 2배(1000px)로 렌더링
INK = "#111111"
WHITE = "#FFFFFF"
GREY = "#A3A3A3"

# 기존 로고 색 (원본 이미지에서 추출)
CORAL = (0xFF, 0x81, 0x84)
PINK = (0xF2, 0x6D, 0xAB)
ORCHID = (0xDC, 0x69, 0xBE)

ACCENTS = {
    "pink": {"label": "핑크 단색", "stops": [PINK]},
    "grad": {"label": "기존 그라데이션", "stops": [CORAL, PINK, ORCHID]},
}


def font(size, weight=900):
    try:
        f = ImageFont.truetype(FONT_VF, size * S)
        f.set_variation_by_axes([weight])
        return f
    except Exception:
        return ImageFont.truetype(FONT_FALLBACK, size * S)


def text_width(text, f, tracking):
    return sum(f.getlength(ch) for ch in text) + tracking * S * (len(text) - 1)


def draw_text(d, x, top, text, f, fill, tracking, line_h):
    """line_h(px, 설계 기준) 높이의 줄 상자 안에 글자 단위로 자간 적용해 그림."""
    asc, desc = f.getmetrics()
    base = top + (line_h * S - (asc + desc)) / 2 + asc
    for ch in text:
        d.text((x, base), ch, font=f, fill=fill, anchor="ls")
        x += f.getlength(ch) + tracking * S


def fill_rect(img, box, stops):
    """단색이면 그대로, 색이 여러 개면 가로 그라데이션으로 채움."""
    x0, y0, x1, y1 = [int(round(v)) for v in box]
    w, h = max(x1 - x0, 1), max(y1 - y0, 1)
    if len(stops) == 1:
        ImageDraw.Draw(img).rectangle([x0, y0, x1, y1], fill=stops[0])
        return
    grad = Image.new("RGB", (w, 1))
    seg = len(stops) - 1
    for i in range(w):
        t = i / max(w - 1, 1) * seg
        k = min(int(t), seg - 1)
        a, b, u = stops[k], stops[k + 1], t - k
        grad.putpixel((i, 0), tuple(round(a[c] + (b[c] - a[c]) * u) for c in range(3)))
    img.paste(grad.resize((w, h)), (x0, y0))


def canvas():
    img = Image.new("RGB", (500 * S, 500 * S), INK)
    return img, ImageDraw.Draw(img)


def opt2(stops):
    img, d = canvas()
    f = font(84)
    lh = 84 * 1.08
    w = max(text_width(t, f, -4) for t in ("커머스의", "모든 것"))
    h = (10 + 18 + 2 * lh) * S
    x, y = (500 * S - w) / 2, (500 * S - h) / 2
    fill_rect(img, [x, y, x + 64 * S, y + 10 * S], stops)
    y += 28 * S
    draw_text(d, x, y, "커머스의", f, WHITE, -4, lh)
    draw_text(d, x, y + lh * S, "모든 것", f, WHITE, -4, lh)
    return img


def opt2a(stops):
    img, d = canvas()
    f = font(84)
    lh = 84 * 1.05
    w1 = text_width("커머스의", f, -4)
    w2 = text_width("모든 것", f, -4) + 28 * S
    w = max(w1, w2)
    h = (lh + 10 + lh + 10) * S
    x, y = (500 * S - w) / 2, (500 * S - h) / 2
    draw_text(d, x, y, "커머스의", f, WHITE, -4, lh)
    y2 = y + (lh + 10) * S
    fill_rect(img, [x, y2, x + w2, y2 + (lh + 10) * S], stops)
    draw_text(d, x + 12 * S, y2 + 2 * S, "모든 것", f, WHITE, -4, lh)
    return img


def opt2b(stops):
    img, d = canvas()
    f = font(80)
    cap = font(13, 700)
    lh = 80 * 1.08
    w = max(text_width(t, f, -4) for t in ("커머스의", "모든 것"))
    h = (28 + 20 + 2 * lh + 20 + 18) * S
    x, y = (500 * S - w) / 2, (500 * S - h) / 2
    # 그라데이션 버전은 기존 왕관의 세 색을 네모 세 개로, 단색 버전은 포인트+흰색 두 개로
    squares = [[c] for c in stops] if len(stops) > 1 else [stops, [(255, 255, 255)]]
    for i, sq in enumerate(squares):
        sx = x + i * 36 * S
        fill_rect(img, [sx, y, sx + 28 * S, y + 28 * S], sq)
    y += 48 * S
    draw_text(d, x, y, "커머스의", f, WHITE, -4, lh)
    draw_text(d, x, y + lh * S, "모든 것", f, WHITE, -4, lh)
    draw_text(d, x, y + (2 * lh + 20) * S, "COMMERCE INSIGHT", cap, GREY, 4, 18)
    return img


def opt2c(stops):
    img, d = canvas()
    f = font(84)
    lh = 84 * 1.08
    w = max(text_width(t, f, -4) for t in ("커머스의", "모든 것"))
    h = (2 * lh + 6) * S
    x, y = (500 * S - w) / 2, (500 * S - h) / 2
    draw_text(d, x, y, "커머스의", f, WHITE, -4, lh)
    y2 = y + (lh + 6) * S
    w2 = text_width("모든 것", f, -4)
    bottom = y2 + lh * S - 10 * S
    fill_rect(img, [x - 6 * S, bottom - 34 * S, x + w2 + 10 * S, bottom], stops)
    draw_text(d, x, y2, "모든 것", f, WHITE, -4, lh)
    return img


def gradient_text(img, x, top, text, f, tracking, line_h, stops):
    """글자 모양을 마스크로 삼아 그라데이션을 입힘."""
    mask = Image.new("L", img.size, 0)
    draw_text(ImageDraw.Draw(mask), x, top, text, f, 255, tracking, line_h)
    box = mask.getbbox()
    layer = Image.new("RGB", img.size)
    fill_rect(layer, box, stops)
    img.paste(layer, (0, 0), mask)


def opt2e(stops, crown=False):
    img, d = canvas()
    f = font(84)
    lh = 84 * 1.08
    w = max(text_width(t, f, -4) for t in ("커머스의", "모든 것"))
    head = 48 if crown else 0
    h = (head + 2 * lh) * S
    x, y = (500 * S - w) / 2, (500 * S - h) / 2
    if crown:
        for i, c in enumerate([CORAL, PINK, ORCHID]):
            sx = x + i * 36 * S
            fill_rect(img, [sx, y, sx + 28 * S, y + 28 * S], [c])
        y += head * S
    draw_text(d, x, y, "커머스의", f, WHITE, -4, lh)
    gradient_text(img, x, y + lh * S, "모든 것", f, -4, lh, stops)
    return img


def opt2f(stops):
    return opt2e(stops, crown=True)


OPTIONS = [
    ("2", "2. 기본", opt2),
    ("2a", "2-A. 하이라이트", opt2a),
    ("2b", "2-B. ■ 기호", opt2b),
    ("2c", "2-C. 형광펜 밑줄", opt2c),
]

NEW_OPTIONS = [
    ("2e", "2-E. 글자 그라데이션", opt2e),
    ("2f", "2-F. 2-E + 세 색 네모", opt2f),
]


def circle(img, size):
    small = img.resize((size, size), Image.LANCZOS)
    mask = Image.new("L", (size * 4, size * 4), 0)
    ImageDraw.Draw(mask).ellipse([0, 0, size * 4 - 1, size * 4 - 1], fill=255)
    mask = mask.resize((size, size), Image.LANCZOS)
    return small, mask


def sheet(rows):
    """rows: [(행 라벨, [(시안 라벨, img), ...]), ...]"""
    col, pad, row_h = 320, 40, 520
    W = pad * 2 + 210 + col * len(rows[0][1])
    H = pad + row_h * len(rows)
    out = Image.new("RGB", (W, H), "#D9E0E6")
    d = ImageDraw.Draw(out)
    label = ImageFont.truetype(FONT_FALLBACK, 22)
    for r, (row_label, items) in enumerate(rows):
        top = pad + row_h * r
        d.text((pad, top + 130), row_label, font=label, fill=INK)
        for i, (name, img) in enumerate(items):
            cx = pad + 210 + col * i
            out.paste(img.resize((280, 280), Image.LANCZOS), (cx, top))
            for size, ox in ((120, 20), (48, 170)):
                sm, mask = circle(img, size)
                out.paste(sm, (cx + ox, top + 300 + (120 - size) // 2), mask)
            d.text((cx, top + 440), name, font=label, fill=INK)
    return out


if __name__ == "__main__":
    rows = []
    for akey, accent in ACCENTS.items():
        items = []
        for key, name, fn in OPTIONS:
            img = fn(accent["stops"])
            img.save(os.path.join(HERE, f"logo-{key}-{akey}.png"))
            items.append((name, img))
        rows.append((accent["label"], items))
    sheet(rows).save(os.path.join(HERE, "logo-compare-brandcolor.png"))

    # 그라데이션 후보만 모아 비교 (기존 2-A, 2-B + 새 아이디어 2-E, 2-F)
    stops = ACCENTS["grad"]["stops"]
    finals = [(n, fn(stops)) for k, n, fn in OPTIONS if k in ("2a", "2b")]
    for key, name, fn in NEW_OPTIONS:
        img = fn(stops)
        img.save(os.path.join(HERE, f"logo-{key}-grad.png"))
        finals.append((name, img))
    sheet([("그라데이션 후보", finals)]).save(os.path.join(HERE, "logo-compare-gradient.png"))
    print("done")
