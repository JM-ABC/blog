"""v12 최종 세트: 스파크라인 워드마크 (2026-12-07 사용자 선택)
'커머스'(Pretendard Black) + '의 모든 것'(Regular) + 라즈베리 스파크라인 + COMMERCE INSIGHT
다듬은 점: 선 30% 두껍게, 점 키움(작은 크기에서도 보이게)
산출물: 정사각 한 줄형 500, 프로필 두 줄형 500, 가로형 1200x400(배경 있음/투명) — 각각 밝은·어두운
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "v9"))
import render_v9 as v9  # noqa: E402

FONTS = v9.FONTS
BLACK_F = os.path.join(FONTS, "Pretendard-Black.otf")
REG_F = os.path.join(FONTS, "Pretendard-Regular.otf")
SEMI_F = os.path.join(FONTS, "Pretendard-SemiBold.otf")
MED_F = os.path.join(FONTS, "Pretendard-Medium.otf")

INK = (20, 20, 20)
PAPER = (244, 241, 235)
WHITE = (255, 255, 255)
RASP = (214, 51, 108)
S = 3

THEMES = {
    "light": {"bg": PAPER, "fg": INK, "sub": (120, 115, 108)},
    "dark": {"bg": INK, "fg": PAPER, "sub": (170, 165, 157)},
}


def F(path, px):
    return ImageFont.truetype(path, max(1, int(px * S)))


def spark_size(u):
    return 3 * u * 0.95 + u * 0.52, u * 2.2 + u * 0.35 + u * 0.52


def spark(d, x, base, u, col=RASP):
    """점 4개 꺾은선. u = 기준 단위(대략 글자 크기의 0.13)"""
    pts = [(0, 0.5), (1, 1.3), (2, 0.9), (3, 2.2)]
    sx = u * 0.95
    xy = [(x + px * sx, base - u * 0.35 - py * u) for px, py in pts]
    d.line([(a * S, b * S) for a, b in xy], fill=col, width=int(u * 0.47 * S), joint="curve")
    for i, (a, b) in enumerate(xy):
        rr = u * (0.52 if i == len(xy) - 1 else 0.25)
        d.ellipse([(a - rr) * S, (b - rr) * S, (a + rr) * S, (b + rr) * S], fill=col)


def english(d, cx, y, size, col, align="center", x0=None):
    fe = F(SEMI_F, size)
    tr = size * 0.36
    s = "COMMERCE INSIGHT"
    we = sum(fe.getlength(c) / S + tr for c in s) - tr
    ex = cx - we / 2 if align == "center" else x0
    for c in s:
        d.text((ex * S, y * S), c, font=fe, fill=col, anchor="lm")
        ex += fe.getlength(c) / S + tr


def line_metrics(size):
    fb, fr = F(BLACK_F, size), F(REG_F, size)
    a = fb.getlength("커머스") / S
    b = fr.getlength("의 모든 것") / S
    u = size * 0.13
    sw, _ = spark_size(u)
    gap = u * 0.9
    return fb, fr, a, b, u, sw, gap


def one_line(d, cx, base, size, th, align="center", x0=None):
    fb, fr, a, b, u, sw, gap = line_metrics(size)
    total = a + b + gap + sw
    x = cx - total / 2 if align == "center" else x0
    d.text((x * S, base * S), "커머스", font=fb, fill=th["fg"], anchor="ls")
    d.text(((x + a) * S, base * S), "의 모든 것", font=fr, fill=th["fg"], anchor="ls")
    spark(d, x + a + b + gap, base, u)
    return x, total


def fit(width, fn):
    size = 20
    while fn(size + 1) <= width:
        size += 1
    return size


def one_line_width(size):
    _, _, a, b, u, sw, gap = line_metrics(size)
    return a + b + gap + sw


# 1) 정사각 한 줄형 500 ------------------------------------------------------
def square_one(theme):
    th = THEMES[theme]
    im, d = v9.canvas(500, 500, th["bg"])
    size = fit(410, one_line_width)
    one_line(d, 250, 262, size, th)
    english(d, 250, 262 + size * 0.58, size * 0.24, th["sub"])
    return v9.down(im)


# 2) 프로필 두 줄형 500 (동그라미로 잘려도 안전하게) -----------------------------
def square_two(theme):
    th = THEMES[theme]
    im, d = v9.canvas(500, 500, th["bg"])

    def widths(size):
        fb, fr = F(BLACK_F, size), F(REG_F, size)
        u = size * 0.13
        sw, _ = spark_size(u)
        l1 = (fb.getlength("커머스") + fr.getlength("의")) / S
        l2 = fr.getlength("모든 것") / S + u * 0.9 + sw
        return max(l1, l2)

    size = fit(330, widths)
    fb, fr = F(BLACK_F, size), F(REG_F, size)
    u = size * 0.13
    sw, _ = spark_size(u)
    a = fb.getlength("커머스") / S
    b = fr.getlength("의") / S
    lh = size * 1.12
    base1 = 250 - lh * 0.5 + size * 0.15
    base2 = base1 + lh
    d.text(((250 - (a + b) / 2) * S, base1 * S), "커머스", font=fb, fill=th["fg"], anchor="ls")
    d.text(((250 - (a + b) / 2 + a) * S, base1 * S), "의", font=fr, fill=th["fg"], anchor="ls")
    w2 = fr.getlength("모든 것") / S
    x2 = 250 - (w2 + u * 0.9 + sw) / 2
    d.text((x2 * S, base2 * S), "모든 것", font=fr, fill=th["fg"], anchor="ls")
    spark(d, x2 + w2 + u * 0.9, base2, u)
    english(d, 250, base2 + size * 0.5, size * 0.17, th["sub"])
    return v9.down(im)


# 3) 가로형 1200x400 (배경 / 투명) --------------------------------------------
def horizontal(theme, transparent=False):
    th = THEMES[theme]
    if transparent:
        im = Image.new("RGBA", (1200 * S, 400 * S), th["bg"] + (0,))
    else:
        im = Image.new("RGB", (1200 * S, 400 * S), th["bg"])
    d = ImageDraw.Draw(im)
    size = fit(780, one_line_width)
    one_line(d, 600, 218, size, th)
    english(d, 600, 218 + size * 0.58, size * 0.22, th["sub"])
    return im.resize((1200, 400), Image.LANCZOS)


def circle(img, sz):
    mk = Image.new("L", (sz * 4, sz * 4), 0)
    ImageDraw.Draw(mk).ellipse([0, 0, sz * 4, sz * 4], fill=255)
    return img.convert("RGB").resize((sz, sz), Image.LANCZOS), mk.resize((sz, sz), Image.LANCZOS)


def main():
    out = {}
    for t in THEMES:
        out[f"square-{t}"] = square_one(t)
        out[f"profile-{t}"] = square_two(t)
        out[f"horizontal-{t}"] = horizontal(t)
        out[f"horizontal-{t}-transparent"] = horizontal(t, True)
    for k, im in out.items():
        im.save(os.path.join(HERE, f"commerce-logo-{k}.png"))

    pad, t = 40, 340
    W = pad * 2 + 2 * (t + 20) + 300
    board = Image.new("RGB", (W, 2200), WHITE)
    bd = ImageDraw.Draw(board)
    big = ImageFont.truetype(BLACK_F, 30)
    sm = ImageFont.truetype(MED_F, 16)
    y = pad
    for title, key in [("① 정사각 한 줄형 500×500 (썸네일)", "square"), ("② 프로필 두 줄형 500×500", "profile")]:
        bd.text((pad, y), title, font=big, fill=INK)
        y += 50
        for j, t_ in enumerate(THEMES):
            im = out[f"{key}-{t_}"]
            board.paste(im.resize((t, t), Image.LANCZOS), (pad + j * (t + 20), y))
            bd.rectangle([pad + j * (t + 20), y, pad + j * (t + 20) + t - 1, y + t - 1], outline=(225, 225, 225))
        ix = pad + 2 * (t + 20) + 10
        bd.text((ix, y), "동그라미 90px · 52px", font=sm, fill=(140, 140, 140))
        for j, t_ in enumerate(THEMES):
            cx = ix
            for sz in [90, 52]:
                ci, mk = circle(out[f"{key}-{t_}"], sz)
                board.paste(ci, (cx, y + 30 + j * 110 + (90 - sz) // 2), mk)
                cx += sz + 20
        y += t + 40
    bd.text((pad, y), "③ 가로형 1200×400 (블로그 상단·카드뉴스, 투명 배경 버전도 저장)", font=big, fill=INK)
    y += 50
    hw = W - pad * 2
    hh = hw // 3
    for t_ in THEMES:
        im = out[f"horizontal-{t_}"]
        board.paste(im.resize((hw, hh), Image.LANCZOS), (pad, y))
        bd.rectangle([pad, y, pad + hw - 1, y + hh - 1], outline=(225, 225, 225))
        y += hh + 16
    board = board.crop((0, 0, W, y + 20))
    board.save(os.path.join(HERE, "v12-final-set.png"))
    print("ok", sorted(out))


if __name__ == "__main__":
    main()
