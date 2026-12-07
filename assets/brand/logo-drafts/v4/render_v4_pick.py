"""로고 v4: 추천안(현재 로고, G1 형광펜) + G1에서 파생한 새 아이디어 4종을 한 화면에 비교"""
import os
import random
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "v3"))
import render_v3_concepts as v3  # noqa: E402
from render_v3_concepts import INK, WHITE, S, N, font, mask, paint, text, text_w  # noqa: E402

LOGO = os.path.join(HERE, "..", "..", "logo")


def bars(md, x, y, unit):
    """현재 로고의 막대 3개 (왼쪽 아래 기준)"""
    hs = [1.0, 1.6, 2.2]
    for i, h in enumerate(hs):
        x0 = x + i * unit * 1.45
        md.rectangle([x0 * S, (y - unit * h) * S, (x0 + unit) * S, y * S], fill=255)


def rough_band(md, x0, x1, ytop, ybot, tilt=0, seed=1, jitter=7):
    """붓으로 그은 듯 가장자리가 거친 형광펜 띠"""
    rnd = random.Random(seed)
    steps = 40
    top, bot = [], []
    for i in range(steps + 1):
        t = i / steps
        x = x0 + (x1 - x0) * t
        dy = -tilt * t
        top.append((x * S, (ytop + dy + rnd.uniform(-jitter, jitter) * 0.5) * S))
        bot.append((x * S, (ybot + dy + rnd.uniform(-jitter, jitter)) * S))
    # 시작은 둥글게, 끝은 붓이 빠지는 느낌으로 살짝 좁게
    end = [(x1 * S + 14 * S, (ytop + ybot) / 2 * S - tilt * S)]
    md.polygon(top + end + bot[::-1], fill=255)


# 현재 로고 (파일 그대로) ------------------------------------------------
def current(icon=False, dark=False):
    name = "commerce-logo-dark.png" if (dark or icon) else "commerce-logo-light.png"
    return Image.open(os.path.join(LOGO, name)).convert("RGB").resize((N, N), Image.LANCZOS)


# H1. 형광펜 + 막대 ------------------------------------------------------
def h1(icon=False, dark=False):
    if icon:
        im = Image.new("RGB", (N, N), INK)
        m = mask(); md = ImageDraw.Draw(m)
        md.polygon([(110 * S, 365 * S), (500 * S, 330 * S), (495 * S, 435 * S), (105 * S, 460 * S)], fill=255)
        bars(md, 170, 205, 26)
        paint(im, m)
        d = ImageDraw.Draw(im)
        text(d, (300, 330), "커모", font(190), WHITE)
        return im
    bg, fg = (INK, WHITE) if dark else (WHITE, INK)
    im = Image.new("RGB", (N, N), bg)
    m = mask(); md = ImageDraw.Draw(m)
    md.polygon([(150 * S, 355 * S), (462 * S, 337 * S), (458 * S, 417 * S), (146 * S, 430 * S)], fill=255)
    bars(md, 112, 165, 20)
    paint(im, m)
    d = ImageDraw.Draw(im)
    text(d, (300, 240), "커머스의", font(100), fg)
    text(d, (300, 365), "모든 것", font(100), fg)
    return im


# H2. 펜 밑줄 ------------------------------------------------------------
def h2(icon=False, dark=False):
    bg, fg = (INK, WHITE) if (dark or icon) else (WHITE, INK)
    im = Image.new("RGB", (N, N), bg)
    m = mask(); md = ImageDraw.Draw(m)
    if icon:
        md.polygon([(115 * S, 385 * S), (488 * S, 372 * S), (490 * S, 398 * S), (118 * S, 415 * S)], fill=255)
        paint(im, m)
        d = ImageDraw.Draw(im)
        text(d, (300, 280), "커모", font(190), WHITE)
        return im
    md.polygon([(148 * S, 410 * S), (464 * S, 400 * S), (465 * S, 418 * S), (150 * S, 430 * S)], fill=255)
    paint(im, m)
    d = ImageDraw.Draw(im)
    text(d, (300, 215), "커머스의", font(100), fg)
    text(d, (300, 335), "모든 것", font(100), fg)
    return im


# H3. 한 줄 가로형 (블로그 헤더·카드뉴스 왼쪽 위용) ------------------------
def h3(icon=False, dark=False):
    if icon:
        return v3.g1(icon=True)
    bg, fg = (INK, WHITE) if dark else (WHITE, INK)
    im = Image.new("RGB", (N, N), bg)
    f = font(64)
    w1 = text_w("커머스의 ", f)
    w2 = text_w("모든 것", f)
    x0 = 300 - (w1 + w2) / 2
    m = mask(); md = ImageDraw.Draw(m)
    hx = x0 + w1
    md.polygon([((hx - 8) * S, 300 * S), ((hx + w2 + 10) * S, 290 * S),
                ((hx + w2 + 8) * S, 340 * S), ((hx - 10) * S, 346 * S)], fill=255)
    paint(im, m)
    d = ImageDraw.Draw(im)
    text(d, (x0, 300), "커머스의 모든 것", f, fg, "lm")
    text(d, (300, 380), "COMMERCE INSIGHT", font(22, 700), (150, 150, 150))
    return im


# H4. 붓 형광펜 (손맛 강조) ----------------------------------------------
def h4(icon=False, dark=False):
    if icon:
        im = Image.new("RGB", (N, N), INK)
        m = mask(); md = ImageDraw.Draw(m)
        rough_band(md, 95, 490, 320, 425, tilt=22, seed=7, jitter=10)
        paint(im, m)
        d = ImageDraw.Draw(im)
        text(d, (300, 300), "커모", font(200), WHITE)
        return im
    bg, fg = (INK, WHITE) if dark else (WHITE, INK)
    im = Image.new("RGB", (N, N), bg)
    m = mask(); md = ImageDraw.Draw(m)
    rough_band(md, 140, 455, 322, 400, tilt=14, seed=3)
    paint(im, m)
    d = ImageDraw.Draw(im)
    text(d, (300, 215), "커머스의", font(100), fg)
    text(d, (300, 340), "모든 것", font(100), fg)
    return im


CONCEPTS = [
    ("현재 로고", "지금 쓰는 확정본 (비교 기준)", current, "current"),
    ("G1. 형광펜", "추천 1순위. 박스 대신 비스듬히 그은 형광펜", v3.g1, "G1"),
    ("H1. 형광펜 + 막대", "G1에 현재 로고의 막대 3개를 남긴 버전", h1, "H1"),
    ("H2. 펜 밑줄", "형광펜보다 얇게, 펜으로 밑줄 하나. 가장 차분함", h2, "H2"),
    ("H3. 한 줄 가로형", "블로그 헤더·카드뉴스 왼쪽 위에 쓰는 가로 버전", h3, "H3"),
    ("H4. 붓 형광펜", "가장자리가 거친 붓 자국. 손맛을 더 살림", h4, "H4"),
]


def make_board():
    v3.GRAD = v3.grad()
    tw, pad, head = 420, 36, 80
    cols, rows = 3, 2
    cell_w = tw * 2 + 20
    cell_h = head + tw + 130
    W = pad + cols * (cell_w + pad)
    H = pad + rows * cell_h
    board = Image.new("RGB", (W, H), WHITE)
    bd = ImageDraw.Draw(board)
    lab = ImageFont.truetype(v3.SANS, 28); lab.set_variation_by_axes([800])
    sub = ImageFont.truetype(v3.MALGUN, 18)
    for i, (name, note, fn, key) in enumerate(CONCEPTS):
        c, r = i % cols, i // cols
        x = pad + c * (cell_w + pad)
        y = pad + r * cell_h
        bd.text((x, y), name, font=lab, fill=INK)
        bd.text((x, y + 40), note, font=sub, fill=(102, 102, 102))
        light, dark, icon = fn(False, False), fn(False, True), fn(True)
        board.paste(light.resize((tw, tw), Image.LANCZOS), (x, y + head))
        bd.rectangle([x, y + head, x + tw - 1, y + head + tw - 1], outline=(226, 226, 226))
        board.paste(dark.resize((tw, tw), Image.LANCZOS), (x + tw + 20, y + head))
        for j, sz in enumerate([100, 48]):
            mk = Image.new("L", (sz * 4, sz * 4), 0)
            ImageDraw.Draw(mk).ellipse([0, 0, sz * 4, sz * 4], fill=255)
            mk = mk.resize((sz, sz), Image.LANCZOS)
            px = x + cell_w // 2 - 80 + j * 130
            py = y + head + tw + 14 + (100 - sz) // 2
            board.paste(icon.resize((sz, sz), Image.LANCZOS), (px, py), mk)
        if key.startswith("H"):
            light.resize((1000, 1000), Image.LANCZOS).save(os.path.join(HERE, f"v4-{key}-light.png"))
            dark.resize((1000, 1000), Image.LANCZOS).save(os.path.join(HERE, f"v4-{key}-dark.png"))
            icon.resize((1000, 1000), Image.LANCZOS).save(os.path.join(HERE, f"v4-{key}-icon.png"))
    board.save(os.path.join(HERE, "v4-compare.png"))
    print("ok")


if __name__ == "__main__":
    make_board()
