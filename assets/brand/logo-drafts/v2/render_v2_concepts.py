"""로고 v2: 처음부터 다시 — 6개 콘셉트 비교 보드"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
SANS = r"C:\Windows\Fonts\NotoSansKR-VF.ttf"
SERIF = r"C:\Windows\Fonts\NotoSerifKR-VF.ttf"
MALGUN = r"C:\Windows\Fonts\malgun.ttf"

INK = "#141414"
PAPER = "#F4F0E8"
ACCENT = "#FF5B23"
WHITE = "#FFFFFF"
GRAY = "#8A8580"

S = 3  # supersampling


def font(path, px, w=900):
    f = ImageFont.truetype(path, int(px * S))
    try:
        f.set_variation_by_axes([w])
    except Exception:
        pass
    return f


def tile(bg):
    return Image.new("RGB", (600 * S, 600 * S), bg)


def T(d, xy, text, f, fill, anchor="mm"):
    d.text((xy[0] * S, xy[1] * S), text, font=f, fill=fill, anchor=anchor)


def R(v):
    return [c * S for c in v]


# A. 상자 모노그램 ------------------------------------------------------
def concept_box(icon_only=False):
    im = tile(PAPER)
    d = ImageDraw.Draw(im)
    cx = 300 if icon_only else 300
    size = 300 if icon_only else 190
    top = 300 - size / 2 if icon_only else 130
    x0 = cx - size / 2
    d.rounded_rectangle(R([x0, top, x0 + size, top + size]), radius=int(size * 0.12 * S), fill=INK)
    # 테이프 띠
    tw = size * 0.22
    d.rectangle(R([cx - tw / 2, top, cx + tw / 2, top + size * 0.30]), fill=ACCENT)
    T(d, (cx, top + size * 0.63), "커", font(SANS, size * 0.52), WHITE)
    if not icon_only:
        T(d, (300, 400), "커머스의 모든 것", font(SANS, 52), INK)
        T(d, (300, 455), "COMMERCE INSIGHT", font(SANS, 20, 700), GRAY)
    return im


# B. 영수증 -----------------------------------------------------------
def receipt(d, x0, y0, w, h, teeth=10):
    pts = [(x0, y0), (x0 + w, y0), (x0 + w, y0 + h)]
    step = w / teeth
    for i in range(teeth):
        pts.append((x0 + w - step * (i + 0.5), y0 + h - step * 0.5))
        pts.append((x0 + w - step * (i + 1), y0 + h))
    pts.append((x0, y0 + h))
    d.polygon([(p[0] * S, p[1] * S) for p in pts], fill=WHITE)


def concept_receipt(icon_only=False):
    im = tile(INK)
    d = ImageDraw.Draw(im)
    if icon_only:
        receipt(d, 180, 120, 240, 340, teeth=8)
        T(d, (300, 230), "커머스", font(SANS, 62), INK)
        d.line(R([210, 300, 390, 300]), fill=INK, width=3 * S)
        T(d, (300, 365), "ALL", font(SANS, 58), ACCENT)
        return im
    receipt(d, 150, 80, 300, 430, teeth=10)
    T(d, (300, 125), "RECEIPT · VOL.137", font(SANS, 16, 600), GRAY)
    T(d, (300, 200), "커머스의", font(SANS, 62), INK)
    T(d, (300, 275), "모든 것", font(SANS, 62), INK)
    for x in range(175, 430, 12):
        d.line(R([x, 330, x + 6, 330]), fill=INK, width=2 * S)
    f = font(SANS, 22, 700)
    T(d, (175, 370), "실적", f, INK, "lm"); T(d, (425, 370), "✓", f, INK, "rm")
    T(d, (175, 405), "트렌드", f, INK, "lm"); T(d, (425, 405), "✓", f, INK, "rm")
    T(d, (175, 445), "TOTAL", font(SANS, 24, 900), ACCENT, "lm")
    T(d, (425, 445), "ALL", font(SANS, 24, 900), ACCENT, "rm")
    return im


# C. 와일드카드 "커머스*" ----------------------------------------------
def asterisk(d, cx, cy, r, color, arms=6, thick=0.30):
    w = r * thick
    for i in range(arms):
        a = math.pi / 2 + i * math.pi / (arms / 2) / 2 * 2 / 2 * 2 / 2
        a = math.pi / 2 + i * (math.pi / arms)
        dx, dy = math.cos(a) * r, math.sin(a) * r
        d.line(R([cx - dx, cy - dy, cx + dx, cy + dy]), fill=color, width=int(w * S))
    for i in range(arms * 2):
        a = math.pi / 2 + i * (math.pi / arms)
        ex, ey = cx + math.cos(a) * r, cy + math.sin(a) * r
        d.ellipse(R([ex - w / 2, ey - w / 2, ex + w / 2, ey + w / 2]), fill=color)


def concept_wildcard(icon_only=False):
    im = tile(PAPER)
    d = ImageDraw.Draw(im)
    if icon_only:
        d.rectangle(R([0, 0, 600, 600]), fill=INK)
        asterisk(d, 300, 300, 150, ACCENT, arms=4, thick=0.30)
        return im
    T(d, (270, 285), "커머스", font(SANS, 130), INK)
    asterisk(d, 500, 225, 42, ACCENT, arms=4, thick=0.30)
    T(d, (300, 410), "커머스의 모든 것", font(SANS, 34, 700), INK)
    T(d, (300, 455), "검색창에 *를 붙이면 '전부'라는 뜻", font(MALGUN, 18, 400), GRAY)
    return im


# D. 세리프 마스트헤드 ---------------------------------------------------
def concept_serif(icon_only=False):
    im = tile(PAPER)
    d = ImageDraw.Draw(im)
    if icon_only:
        d.rectangle(R([0, 0, 600, 600]), fill=INK)
        T(d, (300, 290), "커", font(SERIF, 300, 900), PAPER)
        d.ellipse(R([440, 400, 480, 440]), fill=ACCENT)
        return im
    d.line(R([90, 200, 510, 200]), fill=INK, width=4 * S)
    T(d, (300, 270), "커머스의 모든 것", font(SERIF, 64, 900), INK)
    d.line(R([90, 340, 510, 340]), fill=INK, width=1 * S)
    T(d, (300, 375), "COMMERCE INSIGHT  ·  SINCE 2024", font(SERIF, 17, 600), GRAY)
    d.ellipse(R([497, 225, 513, 241]), fill=ACCENT)
    return im


# E. 가격표 태그 --------------------------------------------------------
def tag(d, cx, cy, w, h, angle, fill, hole_bg):
    pts = [(-w / 2 + h * 0.4, -h / 2), (w / 2, -h / 2), (w / 2, h / 2),
           (-w / 2 + h * 0.4, h / 2), (-w / 2, 0)]
    ca, sa = math.cos(angle), math.sin(angle)
    rot = [((x * ca - y * sa + cx) * S, (x * sa + y * ca + cy) * S) for x, y in pts]
    d.polygon(rot, fill=fill)
    hx, hy = -w / 2 + h * 0.28, 0
    rx, ry = hx * ca - hy * sa + cx, hx * sa + hy * ca + cy
    r = h * 0.09
    d.ellipse(R([rx - r, ry - r, rx + r, ry + r]), fill=hole_bg)


def rotated_text(base, text, f, fill, center, angle_deg):
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.text((center[0] * S, center[1] * S), text, font=f, fill=fill, anchor="mm")
    layer = layer.rotate(-angle_deg, center=(center[0] * S, center[1] * S), resample=Image.BICUBIC)
    base.paste(layer, (0, 0), layer)


def concept_tag(icon_only=False):
    im = tile(PAPER)
    d = ImageDraw.Draw(im)
    if icon_only:
        d.rectangle(R([0, 0, 600, 600]), fill=INK)
        tag(d, 300, 300, 440, 220, math.radians(-12), ACCENT, INK)
        rotated_text(im, "커모", font(SANS, 120), WHITE, (330, 293), -12)
        return im
    tag(d, 300, 250, 470, 170, math.radians(-8), INK, PAPER)
    rotated_text(im, "커머스의 모든 것", font(SANS, 46), WHITE, (325, 245), -8)
    T(d, (300, 420), "SALE이 아니라 SCALE을 읽는 곳", font(MALGUN, 20, 400), GRAY)
    d.rectangle(R([255, 455, 345, 461]), fill=ACCENT)
    return im


# F. 스탬프 씰 ---------------------------------------------------------
def ring_text(base, text, f, fill, cx, cy, r):
    n = len(text)
    for i, ch in enumerate(text):
        a = -math.pi / 2 + 2 * math.pi * i / n
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        layer = Image.new("RGBA", (200 * S, 200 * S), (0, 0, 0, 0))
        ImageDraw.Draw(layer).text((100 * S, 100 * S), ch, font=f, fill=fill, anchor="mm")
        layer = layer.rotate(-math.degrees(a) - 90, resample=Image.BICUBIC)
        base.paste(layer, (int(x * S - 100 * S), int(y * S - 100 * S)), layer)


def concept_seal(icon_only=False):
    im = tile(INK if icon_only else PAPER)
    d = ImageDraw.Draw(im)
    R0 = 250 if icon_only else 200
    cy = 300 if icon_only else 270
    d.ellipse(R([300 - R0, cy - R0, 300 + R0, cy + R0]), fill=ACCENT)
    d.ellipse(R([300 - R0 * 0.66, cy - R0 * 0.66, 300 + R0 * 0.66, cy + R0 * 0.66]), fill=INK)
    ring_text(im, "COMMERCE·INSIGHT·BRIEFING·", font(SANS, R0 * 0.13, 800), INK, 300, cy, R0 * 0.83)
    T(d, (300, cy - R0 * 0.02), "커모", font(SANS, R0 * 0.42), WHITE)
    if not icon_only:
        T(d, (300, 520), "커머스의 모든 것", font(SANS, 34, 800), INK)
    return im


CONCEPTS = [
    ("A. 상자 모노그램", "택배상자 + '커'. 아이콘 하나로 바로 알아봄", concept_box),
    ("B. 영수증", "숫자·실적 읽는 채널. 계산서 끝에 TOTAL = ALL", concept_receipt),
    ("C. 와일드카드 커머스*", "검색의 * = 전부. 이름 뜻을 기호 하나로", concept_wildcard),
    ("D. 세리프 마스트헤드", "신문·매거진 제호. 가장 차분하고 오래감", concept_serif),
    ("E. 가격표 태그", "커머스 상징물 그대로. 경쾌하고 눈에 띔", concept_tag),
    ("F. 스탬프 씰", "원형 프로필에 꼭 맞는 배지형", concept_seal),
]


def make_board():
    tw, pad, head = 600, 40, 90
    cols, rows = 3, 2
    cell_h = head + tw + 150
    W = pad + cols * (tw + pad)
    H = pad + rows * cell_h
    board = Image.new("RGB", (W, H), WHITE)
    bd = ImageDraw.Draw(board)
    lab = ImageFont.truetype(SANS, 30); lab.set_variation_by_axes([800])
    sub = ImageFont.truetype(MALGUN, 19)
    for i, (name, note, fn) in enumerate(CONCEPTS):
        c, r = i % cols, i // cols
        x = pad + c * (tw + pad)
        y = pad + r * cell_h
        bd.text((x, y), name, font=lab, fill=INK)
        bd.text((x, y + 44), note, font=sub, fill="#666666")
        main = fn(False).resize((tw, tw), Image.LANCZOS)
        board.paste(main, (x, y + head))
        bd.rectangle([x, y + head, x + tw - 1, y + head + tw - 1], outline="#E2E2E2")
        icon = fn(True).resize((600, 600), Image.LANCZOS)
        for j, sz in enumerate([110, 56]):
            mask = Image.new("L", (sz * 4, sz * 4), 0)
            ImageDraw.Draw(mask).ellipse([0, 0, sz * 4, sz * 4], fill=255)
            mask = mask.resize((sz, sz), Image.LANCZOS)
            ic = icon.resize((sz, sz), Image.LANCZOS)
            px = x + tw // 2 - 90 + j * 150
            py = y + head + tw + 20 + (110 - sz) // 2
            board.paste(ic, (px, py), mask)
        fn(False).resize((1000, 1000), Image.LANCZOS).save(os.path.join(HERE, f"v2-{name[0]}.png"))
        fn(True).resize((1000, 1000), Image.LANCZOS).save(os.path.join(HERE, f"v2-{name[0]}-icon.png"))
    out = os.path.join(HERE, "v2-compare.png")
    board.save(out)
    print(out)


if __name__ == "__main__":
    make_board()
