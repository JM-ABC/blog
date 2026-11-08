"""최종 후보 라인업: 기존 안 중 추린 3개 + 새 방향 3개."""
import math
import os
from PIL import Image, ImageDraw, ImageFont
import render_logos as R
import render_logos_round4 as K
from render_k2_refine import refined

S = R.S
SIZE = 1000
INK = (0x11, 0x11, 0x11)
WHITE = (255, 255, 255)
THREE = [R.CORAL, R.PINK, R.ORCHID]
TR = -4


def kfont(px, weight=900):
    f = ImageFont.truetype(R.FONT_VF, px)
    f.set_variation_by_axes([weight])
    return f


def width(text, f, tr):
    return sum(f.getlength(c) for c in text) + tr * (len(text) - 1)


def put(d, x, base, text, f, fill, tr):
    for ch in text:
        d.text((x, base), ch, font=f, fill=fill, anchor="ls")
        x += f.getlength(ch) + tr


def grad_fill(img, mask, box):
    lay = Image.new("RGB", img.size)
    R.fill_rect(lay, box, THREE)
    img.paste(lay, (0, 0), mask)


def fit_on(mark, bg, ratio=0.80):
    mark = mark.crop(mark.getbbox())
    w, h = mark.size
    k = ratio * SIZE / math.hypot(w, h)
    mark = mark.resize((round(w * k), round(h * k)), Image.LANCZOS)
    out = Image.new("RGB", (SIZE, SIZE), bg)
    out.paste(mark, ((SIZE - mark.width) // 2, (SIZE - mark.height) // 2), mark)
    return out


# ── 새 방향 1: 도넛 링 (원형 프로필에 딱 맞는 원 그래프 테두리) ─────────────
def donut():
    big = SIZE * 3
    img = Image.new("RGB", (big, big), INK)
    m = Image.new("L", (big, big), 0)
    md = ImageDraw.Draw(m)
    c, r, t = big / 2, big * 0.40, big * 0.055
    # 세 조각 (40%, 33%, 27%) 사이에 틈
    shares, gap, start = [0.40, 0.33, 0.27], 7, -90
    for share, col in zip(shares, THREE):
        sweep = 360 * share
        seg = Image.new("L", (big, big), 0)
        ImageDraw.Draw(seg).arc([c - r, c - r, c + r, c + r], start + gap / 2,
                               start + sweep - gap / 2, fill=255, width=round(t))
        img.paste(Image.new("RGB", (big, big), col), (0, 0), seg)
        start += sweep
    d = ImageDraw.Draw(img)
    f = kfont(round(big * 0.135))
    tr = -big * 0.004
    lh = big * 0.15
    w = width("커머스의", f, tr)
    x = c - w / 2
    put(d, x, c - lh * 0.12, "커머스의", f, WHITE, tr)
    w2 = width("모든 것", f, tr)
    # 둘째 줄은 그라데이션 글자
    tm = Image.new("L", (big, big), 0)
    put(ImageDraw.Draw(tm), c - w2 / 2, c + lh * 0.88, "모든 것", f, 255, tr)
    grad_fill(img, tm, tm.getbbox())
    return img.resize((SIZE, SIZE), Image.LANCZOS)


# ── 새 방향 2: 쇼핑백 안의 막대그래프 심볼 + 한 줄 이름 ────────────────────
def bag():
    big = 3000
    img = Image.new("RGBA", (big, big), (0, 0, 0, 0))
    m = Image.new("L", (big, big), 0)
    md = ImageDraw.Draw(m)
    cx = big / 2
    bw, bh, top = 900, 760, 700
    body = [cx - bw / 2, top, cx + bw / 2, top + bh]
    md.rounded_rectangle(body, radius=90, fill=255)
    # 손잡이
    hw, hh, th = 420, 300, 70
    md.arc([cx - hw / 2, top - hh, cx + hw / 2, top + hh], 180, 360, fill=255, width=th)
    grad_fill(img, m, [body[0], top - hh, body[2], body[3]])
    d = ImageDraw.Draw(img)
    # 가방 안 막대 세 개 (검정으로 뚫린 느낌)
    bars_w, gap = 130, 60
    total = 3 * bars_w + 2 * gap
    bottom = top + bh - 150
    for i, hgt in enumerate((180, 300, 430)):
        x0 = cx - total / 2 + i * (bars_w + gap)
        d.rounded_rectangle([x0, bottom - hgt, x0 + bars_w, bottom], radius=22, fill=INK)
        d.rectangle([x0, bottom - 22, x0 + bars_w, bottom], fill=INK)
    f = kfont(250)
    text = "커머스의 모든 것"
    w = width(text, f, -10)
    put(d, cx - w / 2, top + bh + 420, text, f, WHITE, -10)
    return fit_on(img, INK, 0.84)


# ── 새 방향 3: 반전 (배경 그라데이션, 검정 글자·막대) ───────────────────────
def inverted():
    bg = Image.new("RGB", (SIZE, SIZE))
    R.fill_rect(bg, [0, 0, SIZE, SIZE], THREE)
    mark = refined(fg=INK, bars_pos="right", solid=INK)
    mark = mark.crop(mark.getbbox())
    w, h = mark.size
    k = 0.80 * SIZE / math.hypot(w, h)
    mark = mark.resize((round(w * k), round(h * k)), Image.LANCZOS)
    bg.paste(mark, ((SIZE - mark.width) // 2, (SIZE - mark.height) // 2), mark)
    return bg


LINEUP = [
    ("A", "K-2 막대 오른쪽", "추천 1순위. 성장 의미 + 하이라이트", lambda: K.fit(refined(bars_pos="right"))),
    ("B", "B-2 세로 네모", "차분하고 정돈된 느낌, 작은 크기에 강함", lambda: K.fit(K.b2())),
    ("C", "2-A 하이라이트", "가장 단순하고 오래 쓰기 좋음", lambda: K.fit(refined(bars_pos="none"))),
    ("D", "도넛 링 (새 방향)", "원형 프로필 테두리 자체가 원그래프", donut),
    ("E", "쇼핑백 차트 (새 방향)", "커머스+분석을 그림 하나로", bag),
    ("F", "반전 그라데이션 (새 방향)", "검정 프로필 사이에서 가장 튐", inverted),
]


def circ(size):
    return K.circ(size)


if __name__ == "__main__":
    col, pad, sizes = 330, 40, [290, 64, 36]
    lab = ImageFont.truetype(R.FONT_FALLBACK, 24)
    sub = ImageFont.truetype(r"C:\Windows\Fonts\malgun.ttf", 16)
    per_row = 3
    block_h = 80 + sum(s + 24 for s in sizes) + 20
    W = pad * 2 + col * per_row
    H = pad + block_h * 2
    sheet = Image.new("RGB", (W, H), "#FFFFFF")
    d = ImageDraw.Draw(sheet)
    for i, (key, name, note, fn) in enumerate(LINEUP):
        img = fn()
        img.save(os.path.join(R.HERE, f"final-{key}.png"))
        cx = pad + col * (i % per_row)
        top = pad + block_h * (i // per_row)
        d.text((cx, top), f"{key}. {name}", font=lab, fill="#111111")
        d.text((cx, top + 34), note, font=sub, fill="#666666")
        y = top + 80
        for s in sizes:
            sheet.paste(img.resize((s, s), Image.LANCZOS), (cx + (290 - s) // 2, y), circ(s))
            y += s + 24
    sheet.save(os.path.join(R.HERE, "logo-final-lineup.png"))
    print("done")
