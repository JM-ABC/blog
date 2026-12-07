"""로고 v6: 사용자 레퍼런스(박물관 지오메트릭 로고, 손낙서 포인트) 기반
공통 원칙: 글자는 검정, 색(핑크)은 작은 포인트 하나, 반듯한 글자 + 손맛 하나
A. '모' 지오메트릭 심볼  B. 핑크 낙서 동그라미  C. 물결 획
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(os.environ["LOCALAPPDATA"], "Microsoft", "Windows", "Fonts")
BLACK_F = os.path.join(FONTS, "Pretendard-Black.otf")
BOLD_F = os.path.join(FONTS, "Pretendard-Bold.otf")
MED_F = os.path.join(FONTS, "Pretendard-Medium.otf")

INK = (20, 20, 20)
PAPER = (244, 241, 235)
WHITE = (255, 255, 255)
PINK = (236, 92, 150)
S = 3
N = 600 * S


def F(path, px):
    return ImageFont.truetype(path, int(px * S))


def colors(dark):
    return (INK, PAPER) if dark else (PAPER, INK)


def stroke(d, pts, width, fill):
    """둥근 끝 펜 선"""
    pts = [(x * S, y * S) for x, y in pts]
    w = width * S
    d.line(pts, fill=fill, width=int(w))
    for x, y in pts:
        d.ellipse([x - w / 2, y - w / 2, x + w / 2, y + w / 2], fill=fill)


# A. '모' 지오메트릭 -------------------------------------------------------
def mo_symbol(d, x, y, u, fg, accent):
    """u 단위 격자로 짠 '모': ㅁ(상자) + ㅗ. 상자 속 핑크 점 하나"""
    t = u * 1.0
    # ㅁ
    d.rectangle([x * S, y * S, (x + 6 * u) * S, (y + 4.6 * u) * S], fill=fg)
    bg_hole = d._image.getpixel((0, 0))
    d.rectangle([(x + t) * S, (y + t) * S, (x + 6 * u - t) * S, (y + 4.6 * u - t) * S], fill=bg_hole)
    cx, cy, r = x + 3 * u, y + 2.3 * u, 0.85 * u
    d.ellipse([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S], fill=accent)
    # ㅗ
    d.rectangle([(x + 2.5 * u) * S, (y + 4.6 * u) * S, (x + 3.5 * u) * S, (y + 6 * u) * S], fill=fg)
    d.rectangle([(x - 0.6 * u) * S, (y + 6 * u) * S, (x + 6.6 * u) * S, (y + 7 * u) * S], fill=fg)


def a(icon=False, dark=False):
    bg, fg = colors(dark or icon)
    im = Image.new("RGB", (N, N), bg)
    d = ImageDraw.Draw(im)
    if icon:
        mo_symbol(d, 300 - 3 * 34, 300 - 3.5 * 34, 34, fg, PINK)
        return im
    u = 17
    mo_symbol(d, 120, 300 - 3.5 * u, u, fg, PINK)
    f = F(BLACK_F, 46)
    d.text((262 * S, 268 * S), "커머스의", font=f, fill=fg, anchor="lm")
    d.text((262 * S, 326 * S), "모든 것", font=f, fill=fg, anchor="lm")
    return im


# B. 핑크 낙서 동그라미 ----------------------------------------------------
def scribble(d, cx, cy, rx, ry, width, fill, tilt=-6):
    """손으로 두 바퀴 돌린 듯한 동그라미 (끝이 살짝 넘침)"""
    pts = []
    tr = math.radians(tilt)
    n = 220
    for i in range(n + 1):
        t = -0.35 + (2 * math.pi * 1.85 + 0.35) * i / n
        wob = 1 + 0.045 * math.sin(3 * t + 0.7) + 0.03 * math.sin(5 * t)
        grow = 1 + 0.06 * (i / n)
        x = math.cos(t) * rx * wob * grow
        y = math.sin(t) * ry * wob * (2 - grow)
        pts.append((cx + x * math.cos(tr) - y * math.sin(tr), cy + x * math.sin(tr) + y * math.cos(tr)))
    stroke(d, pts, width, fill)


def b(icon=False, dark=False):
    bg, fg = colors(dark or icon)
    im = Image.new("RGB", (N, N), bg)
    d = ImageDraw.Draw(im)
    if icon:
        scribble(d, 300, 305, 175, 140, 15, PINK)
        d.text((300 * S, 300 * S), "모", font=F(BLACK_F, 230), fill=fg, anchor="mm")
        return im
    f = F(BLACK_F, 60)
    gap = 44
    w1 = f.getlength("커머스의") / S
    w2 = f.getlength("모든 것") / S
    x0 = 300 - (w1 + gap + w2) / 2
    scribble(d, x0 + w1 + gap + w2 / 2, 302, w2 / 2 + 22, 58, 6, PINK)
    d.text((x0 * S, 300 * S), "커머스의", font=f, fill=fg, anchor="lm")
    d.text(((x0 + w1 + gap) * S, 300 * S), "모든 것", font=f, fill=fg, anchor="lm")
    return im


# C. 물결 획 --------------------------------------------------------------
def glyph_wave(im, ch, f, xy, fg, bg, wave_w):
    """글자 하나를 그리되 맨 아래 가로획(ㅗ의 ㅡ)을 핑크 물결로 바꿈"""
    lay = Image.new("L", im.size, 0)
    ld = ImageDraw.Draw(lay)
    ld.text(xy, ch, font=f, fill=255, anchor="lm")
    bbox = lay.getbbox()
    x0, y0, x1, y1 = bbox
    # 아래에서부터 '가로로 넓게 찬' 행을 찾아 가로획 범위를 잡는다
    px = lay.load()
    gw = x1 - x0
    rows = []
    for y in range(y1 - 1, y0, -1):
        filled = sum(1 for x in range(x0, x1, 2) if px[x, y] > 128) * 2
        if filled > gw * 0.7:
            rows.append(y)
        elif rows:
            break
    top, bot = min(rows), max(rows)
    ImageDraw.Draw(lay).rectangle([x0 - 2, top - 2, x1 + 2, bot + 2], fill=0)
    im.paste(Image.new("RGB", im.size, fg), (0, 0), lay)
    d = ImageDraw.Draw(im)
    mid = (top + bot) / 2 / S
    amp = (bot - top) / S * 0.55
    xs, xe = x0 / S, x1 / S
    pts = [(xs + (xe - xs) * i / 60, mid + amp * math.sin(i / 60 * 2 * math.pi * 1.5)) for i in range(61)]
    stroke(d, pts, wave_w, PINK)
    return x1 / S


def c(icon=False, dark=False):
    bg, fg = colors(dark or icon)
    im = Image.new("RGB", (N, N), bg)
    d = ImageDraw.Draw(im)
    if icon:
        pts = [(150 + 300 * i / 60, 300 - 55 * math.sin(i / 60 * 2 * math.pi * 1.5)) for i in range(61)]
        stroke(d, pts, 52, PINK)
        return im
    f = F(BLACK_F, 64)
    total = f.getlength("커머스의 모든 것") / S
    x = 300 - total / 2
    d.text((x * S, 300 * S), "커머스의 모", font=f, fill=fg, anchor="lm")
    x += f.getlength("커머스의 모") / S
    glyph_wave(im, "든", f, (x * S, 300 * S), fg, bg, 11)
    x += f.getlength("든") / S
    ImageDraw.Draw(im).text((x * S, 300 * S), " 것", font=f, fill=fg, anchor="lm")
    return im


CONCEPTS = [
    ("A. '모' 지오메트릭", "ㅁ은 상자(커머스), 안의 핑크 점은 그중 짚어 보는 한 가지. 박물관 로고식", a),
    ("B. 핑크 낙서 동그라미", "분석가가 중요한 숫자에 펜으로 동그라미 치는 손짓", b),
    ("C. 물결 획", "'든'의 가로획을 핑크 물결로. 오르내리는 시장 흐름", c),
]


def circle(img, sz):
    mk = Image.new("L", (sz * 4, sz * 4), 0)
    ImageDraw.Draw(mk).ellipse([0, 0, sz * 4, sz * 4], fill=255)
    return img.resize((sz, sz), Image.LANCZOS), mk.resize((sz, sz), Image.LANCZOS)


def make_board():
    t, pad, head = 380, 40, 84
    icon_w = 300
    row_w = t * 2 + 20 + icon_w
    W = pad * 2 + row_w
    row_h = head + t + 40
    H = pad + row_h * 3 + 330
    board = Image.new("RGB", (W, H), WHITE)
    bd = ImageDraw.Draw(board)
    lab = ImageFont.truetype(BLACK_F, 30)
    sub = ImageFont.truetype(MED_F, 19)
    icons = []
    for i, (name, note, fn) in enumerate(CONCEPTS):
        x, y = pad, pad + i * row_h
        bd.text((x, y), name, font=lab, fill=INK)
        bd.text((x, y + 44), note, font=sub, fill=(100, 100, 100))
        key = name.split(".")[0]
        light, dark, ic = fn(), fn(dark=True), fn(icon=True)
        board.paste(light.resize((t, t), Image.LANCZOS), (x, y + head))
        board.paste(dark.resize((t, t), Image.LANCZOS), (x + t + 20, y + head))
        for nm, im in [("light", light), ("dark", dark), ("icon", ic)]:
            im.resize((1000, 1000), Image.LANCZOS).save(os.path.join(HERE, f"v6-{key}-{nm}.png"))
        icons.append((name, ic))
        ix = x + 2 * (t + 20) + 20
        iy = y + head + 120
        for k, sz in enumerate([120, 56, 32]):
            im, mk = circle(ic, sz)
            board.paste(im, (ix + [0, 145, 225][k], iy + (120 - sz) // 2), mk)
    ly = pad + row_h * 3
    bd.text((pad, ly), "실제로 보이는 크기 (목록 아이콘 지름 52px)", font=lab, fill=INK)
    cur = Image.open(os.path.join(HERE, "..", "..", "logo", "commerce-logo-dark.png")).convert("RGB")
    rows = [("지금 로고", cur)] + icons
    for k, (nm, ic) in enumerate(rows):
        cc, r = k % 2, k // 2
        x = pad + cc * (row_w // 2)
        y = ly + 60 + r * 118
        bd.rounded_rectangle([x, y, x + row_w // 2 - 20, y + 100], radius=14, fill=(248, 247, 244))
        im, mk = circle(ic, 52)
        board.paste(im, (x + 22, y + 24), mk)
        bd.text((x + 92, y + 26), "커머스의 모든 것", font=ImageFont.truetype(BOLD_F, 20), fill=INK)
        bd.text((x + 92, y + 56), nm, font=ImageFont.truetype(MED_F, 16), fill=(130, 130, 130))
    board.save(os.path.join(HERE, "v6-compare.png"))
    print("ok", board.size)


if __name__ == "__main__":
    make_board()
