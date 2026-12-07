"""로고 v8: 강조는 '커머스'와 '인사이트'에만 (사용자 피드백 2026-12-07)
워드마크: '커머스'만 굵게, '의 모든 것'은 가늘게 + 작은 영문 COMMERCE INSIGHT
심볼: 커머스 + 인사이트를 담은 기하 도형 (레퍼런스: 박물관 지오메트릭 로고)
"""
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(os.environ["LOCALAPPDATA"], "Microsoft", "Windows", "Fonts")
BLACK_F = os.path.join(FONTS, "Pretendard-Black.otf")
BOLD_F = os.path.join(FONTS, "Pretendard-Bold.otf")
SEMI_F = os.path.join(FONTS, "Pretendard-SemiBold.otf")
MED_F = os.path.join(FONTS, "Pretendard-Medium.otf")
LIGHT_F = os.path.join(FONTS, "Pretendard-Light.otf")

INK = (20, 20, 20)
PAPER = (244, 241, 235)
WHITE = (255, 255, 255)
PINK = (236, 92, 150)
GRAY_L = (120, 116, 110)
GRAY_D = (170, 166, 160)
S = 3
N = 600 * S


def F(path, px):
    return ImageFont.truetype(path, int(px * S))


def R(v):
    return [c * S for c in v]


def base(dark):
    bg, fg = (INK, PAPER) if dark else (PAPER, INK)
    im = Image.new("RGB", (N, N), bg)
    return im, ImageDraw.Draw(im), bg, fg


def tracked(d, x, y, s, f, fill, track):
    """자간을 벌린 영문 (왼쪽 기준)"""
    for ch in s:
        d.text((x * S, y * S), ch, font=f, fill=fill, anchor="lm")
        x += f.getlength(ch) / S + track
    return x


def tracked_w(s, f, track):
    return sum(f.getlength(ch) / S + track for ch in s) - track


def wordmark(d, x, y, fg, dark, size=44, align="left", light_font=LIGHT_F):
    """'커머스'만 굵게, '의 모든 것'은 가늘게. 아래 작은 영문"""
    fb, fl = F(BLACK_F, size), F(light_font, size)
    w1 = fb.getlength("커머스") / S
    w2 = fl.getlength("의 모든 것") / S
    fe = F(SEMI_F, size * 0.3)
    tr = size * 0.09
    we = tracked_w("COMMERCE INSIGHT", fe, tr)
    if align == "center":
        x0 = x - (w1 + w2) / 2
        xe = x - we / 2
    else:
        x0 = xe = x
    d.text((x0 * S, y * S), "커머스", font=fb, fill=fg, anchor="ls")
    d.text(((x0 + w1) * S, y * S), "의 모든 것", font=fl, fill=fg, anchor="ls")
    tracked(d, xe, y + size * 0.62, "COMMERCE INSIGHT", fe, GRAY_D if dark else GRAY_L, tr)
    return w1 + w2


# I1. C + 점 — Commerce(C)가 감싼 인사이트 한 점 ------------------------------
def c_dot(d, cx, cy, r, th, fg, bg):
    d.ellipse(R([cx - r, cy - r, cx + r, cy + r]), fill=fg)
    d.ellipse(R([cx - r + th, cy - r + th, cx + r - th, cy + r - th]), fill=bg)
    d.pieslice(R([cx - r - 2, cy - r - 2, cx + r + 2, cy + r + 2]), -42, 42, fill=bg)
    pr = th * 0.62
    d.ellipse(R([cx - pr, cy - pr, cx + pr, cy + pr]), fill=PINK)


def i1(icon=False, dark=False):
    im, d, bg, fg = base(dark or icon)
    if icon:
        c_dot(d, 305, 300, 150, 52, fg, bg)
        return im
    c_dot(d, 150, 292, 52, 18, fg, bg)
    wordmark(d, 228, 304, fg, dark or icon, 40)
    return im


# I2. 쇼핑백 + 렌즈 — 커머스를 들여다본다 --------------------------------------
def bag(d, x, y, w, h, fg, bg):
    hw = w * 0.5
    th = w * 0.11
    hx0, hx1 = x + (w - hw) / 2, x + (w + hw) / 2
    d.ellipse(R([hx0, y - hw / 2, hx1, y + hw / 2]), fill=fg)
    d.ellipse(R([hx0 + th, y - hw / 2 + th, hx1 - th, y + hw / 2 - th]), fill=bg)
    d.rounded_rectangle(R([x, y, x + w, y + h]), radius=w * 0.06 * S / S, fill=fg)
    lr = w * 0.2
    cx, cy = x + w / 2, y + h * 0.55
    d.ellipse(R([cx - lr, cy - lr, cx + lr, cy + lr]), fill=PINK)


def i2(icon=False, dark=False):
    im, d, bg, fg = base(dark or icon)
    if icon:
        bag(d, 300 - 120, 230, 240, 210, fg, bg)
        return im
    bag(d, 105, 276, 86, 76, fg, bg)
    wordmark(d, 222, 308, fg, dark, 40)
    return im


# I3. 가격표 + 핀 — 상품 하나에서 핵심을 짚는다 --------------------------------
def price_tag(d, x, y, w, h, fg):
    n = h * 0.5
    d.polygon(R([x + n, y, x + w, y, x + w, y + h, x + n, y + h, x, y + h / 2]), fill=fg)
    r = h * 0.15
    cx, cy = x + n * 0.95, y + h / 2
    d.ellipse(R([cx - r, cy - r, cx + r, cy + r]), fill=PINK)


def i3(icon=False, dark=False):
    im, d, bg, fg = base(dark or icon)
    if icon:
        price_tag(d, 120, 210, 360, 180, fg)
        return im
    price_tag(d, 92, 266, 108, 56, fg)
    wordmark(d, 224, 306, fg, dark, 40)
    return im


# I4. 워드마크만 — 기호 없이 '커머스'만 무겁게 ---------------------------------
def i4(icon=False, dark=False):
    im, d, bg, fg = base(dark or icon)
    if icon:
        f = F(BLACK_F, 150)
        d.text((300 * S, 300 * S), "커머스", font=f, fill=fg, anchor="mm")
        bb = d.textbbox((300 * S, 300 * S), "커머스", font=f, anchor="mm")
        r = 16
        d.ellipse(R([bb[2] / S + 4, bb[3] / S - 2 * r, bb[2] / S + 4 + 2 * r, bb[3] / S]), fill=PINK)
        return im
    w = wordmark(d, 300, 300, fg, dark, 60, align="center")
    return im


CONCEPTS = [
    ("I1. C + 점", "Commerce의 C가 인사이트 한 점(핑크)을 감싸 쥔 모양", i1),
    ("I2. 쇼핑백 + 렌즈", "쇼핑백(커머스) 안을 들여다보는 핑크 렌즈(인사이트)", i2),
    ("I3. 가격표 + 핀", "가격표(상품) 구멍 자리에 핑크 핀. 핵심을 짚는다", i3),
    ("I4. 워드마크만", "기호 없이 '커머스'만 굵게. 아이콘은 '커머스' + 핑크 점", i4),
]


def circle(img, sz):
    mk = Image.new("L", (sz * 4, sz * 4), 0)
    ImageDraw.Draw(mk).ellipse([0, 0, sz * 4, sz * 4], fill=255)
    return img.resize((sz, sz), Image.LANCZOS), mk.resize((sz, sz), Image.LANCZOS)


def make_board():
    t, pad, head = 340, 40, 84
    icon_w = 300
    row_w = t * 2 + 20 + icon_w
    W = pad * 2 + row_w
    row_h = head + t + 40
    H = pad + row_h * len(CONCEPTS) + 60 + 118 * 3 + 20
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
            im.resize((1000, 1000), Image.LANCZOS).save(os.path.join(HERE, f"v8-{key}-{nm}.png"))
        icons.append((name, ic))
        ix = x + 2 * (t + 20) + 20
        iy = y + head + 110
        for k, sz in enumerate([120, 56, 32]):
            im, mk = circle(ic, sz)
            board.paste(im, (ix + [0, 145, 225][k], iy + (120 - sz) // 2), mk)
    ly = pad + row_h * len(CONCEPTS)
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
    board.save(os.path.join(HERE, "v8-compare.png"))
    print("ok", board.size)


if __name__ == "__main__":
    make_board()
