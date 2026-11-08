"""로고 v3: 기존 톤(코랄→핑크 그라데이션, 블랙/화이트, 굵은 고딕) 유지, 구성만 새로"""
import math
import os
from PIL import Image, ImageDraw, ImageFont, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
SANS = r"C:\Windows\Fonts\NotoSansKR-VF.ttf"
MALGUN = r"C:\Windows\Fonts\malgun.ttf"

INK = (17, 17, 17)
WHITE = (255, 255, 255)
G0 = (0xFF, 0x81, 0x85)
G1 = (0xDC, 0x69, 0xBE)
S = 3
N = 600 * S


def font(px, w=900):
    f = ImageFont.truetype(SANS, int(px * S))
    f.set_variation_by_axes([w])
    return f


def grad(angle_deg=0):
    """캔버스 전체 크기의 좌→우(또는 기울어진) 그라데이션"""
    g = Image.new("RGB", (N, N))
    px = g.load()
    a = math.radians(angle_deg)
    ca, sa = math.cos(a), math.sin(a)
    col = []
    for i in range(256):
        t = i / 255
        col.append(tuple(int(G0[k] + (G1[k] - G0[k]) * t) for k in range(3)))
    line = Image.new("RGB", (N, 1))
    lp = line.load()
    for x in range(N):
        lp[x, 0] = col[int(x / (N - 1) * 255)]
    g = line.resize((N, N))
    if angle_deg:
        g = g.rotate(angle_deg, resample=Image.BICUBIC, expand=False)
    return g


GRAD = None


def paint(im, mask):
    """mask(L) 영역을 그라데이션으로 칠함"""
    im.paste(GRAD, (0, 0), mask)


def mask():
    return Image.new("L", (N, N), 0)


def P(*v):
    return [c * S for c in v]


def text(d, xy, s, f, fill, anchor="mm"):
    d.text((xy[0] * S, xy[1] * S), s, font=f, fill=fill, anchor=anchor)


def text_w(s, f):
    b = f.getbbox(s)
    return (b[2] - b[0]) / S


# G1. 형광펜 -----------------------------------------------------------
def g1(icon=False, dark=False):
    bg, fg = (INK, WHITE) if dark else (WHITE, INK)
    im = Image.new("RGB", (N, N), bg)
    m = mask(); md = ImageDraw.Draw(m)
    if icon:
        im = Image.new("RGB", (N, N), INK)
        md.polygon([(110 * S, 340 * S), (500 * S, 300 * S), (495 * S, 410 * S), (105 * S, 440 * S)], fill=255)
        paint(im, m)
        d = ImageDraw.Draw(im)
        text(d, (300, 300), "커모", font(200), WHITE)
        return im
    md.polygon([(150 * S, 330 * S), (462 * S, 312 * S), (458 * S, 392 * S), (146 * S, 405 * S)], fill=255)
    paint(im, m)
    d = ImageDraw.Draw(im)
    text(d, (300, 215), "커머스의", font(100), fg)
    text(d, (300, 340), "모든 것", font(100), fg)
    return im


# G2. 그라데이션 글자 ---------------------------------------------------
def g2(icon=False, dark=False):
    bg, fg = (INK, WHITE) if dark or icon else (WHITE, INK)
    im = Image.new("RGB", (N, N), bg)
    d = ImageDraw.Draw(im)
    m = mask(); md = ImageDraw.Draw(m)
    if icon:
        md.text((300 * S, 300 * S), "모", font=font(330), fill=255, anchor="mm")
        paint(im, m)
        return im
    text(d, (300, 215), "커머스의", font(96), fg)
    md.text((300 * S, 350 * S), "모든 것", font=font(136), fill=255, anchor="mm")
    paint(im, m)
    return im


# G3. 검색창 ----------------------------------------------------------
def g3(icon=False, dark=False):
    bg, fg = (INK, WHITE) if dark or icon else (WHITE, INK)
    im = Image.new("RGB", (N, N), bg)
    m = mask(); md = ImageDraw.Draw(m)
    if icon:
        md.rounded_rectangle(P(70, 200, 530, 400), radius=100 * S, fill=255)
        paint(im, m)
        d = ImageDraw.Draw(im)
        text(d, (270, 300), "커모", font(130), WHITE)
        d.rectangle(P(405, 240, 419, 360), fill=WHITE)
        return im
    md.rounded_rectangle(P(55, 230, 545, 370), radius=70 * S, fill=255)
    md.rounded_rectangle(P(63, 238, 537, 362), radius=62 * S, fill=0)
    paint(im, m)
    d = ImageDraw.Draw(im)
    f = font(50)
    w = text_w("커머스의 모든 것", f)
    x0 = 105
    text(d, (x0, 300), "커머스의 모든 것", f, fg, "lm")
    m2 = mask(); ImageDraw.Draw(m2).rectangle(P(x0 + w + 10, 268, x0 + w + 16, 332), fill=255)
    paint(im, m2)
    return im


# G4. 뷰파인더 브래킷 ----------------------------------------------------
def brackets(md, x0, y0, x1, y1, L, t):
    for (cx, cy, sx, sy) in [(x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)]:
        md.rectangle(P(min(cx, cx + sx * L), min(cy, cy + sy * t), max(cx, cx + sx * L), max(cy, cy + sy * t)), fill=255)
        md.rectangle(P(min(cx, cx + sx * t), min(cy, cy + sy * L), max(cx, cx + sx * t), max(cy, cy + sy * L)), fill=255)


def g4(icon=False, dark=False):
    bg, fg = (INK, WHITE) if dark or icon else (WHITE, INK)
    im = Image.new("RGB", (N, N), bg)
    m = mask(); md = ImageDraw.Draw(m)
    d = ImageDraw.Draw(im)
    if icon:
        brackets(md, 110, 150, 490, 450, 90, 26)
        paint(im, m)
        text(d, (300, 292), "커모", font(150), WHITE)
        return im
    brackets(md, 110, 130, 490, 450, 70, 16)
    paint(im, m)
    text(d, (300, 230), "커머스의", font(92), fg)
    text(d, (300, 350), "모든 것", font(92), fg)
    return im


# G5. 그라데이션 앱 아이콘 + 워드마크 ------------------------------------
def g5(icon=False, dark=False):
    bg, fg = (INK, WHITE) if dark else (WHITE, INK)
    im = Image.new("RGB", (N, N), INK if icon else bg)
    m = mask(); md = ImageDraw.Draw(m)
    if icon:
        md.rectangle(P(0, 0, 600, 600), fill=255)
        paint(im, m)
        d = ImageDraw.Draw(im)
        text(d, (300, 205), "커머스", font(125), WHITE)
        text(d, (300, 390), "모든것", font(125), WHITE)
        return im
    md.rounded_rectangle(P(205, 95, 395, 285), radius=48 * S, fill=255)
    paint(im, m)
    d = ImageDraw.Draw(im)
    text(d, (300, 152), "커머스", font(46), WHITE)
    text(d, (300, 225), "모든것", font(46), WHITE)
    text(d, (300, 375), "커머스의 모든 것", font(56), fg)
    text(d, (300, 430), "e-commerce insight", font(20, 600), (150, 150, 150))
    return im


# G6. 기울어진 띠 ------------------------------------------------------
def g6(icon=False, dark=False):
    bg, fg = (INK, WHITE) if dark or icon else (WHITE, INK)
    im = Image.new("RGB", (N, N), bg)
    m = mask(); md = ImageDraw.Draw(m)
    sk = 22
    if icon:
        md.polygon([(70 * S, 200 * S), (560 * S, 200 * S), (530 * S, 400 * S), (40 * S, 400 * S)], fill=255)
        paint(im, m)
        d = ImageDraw.Draw(im)
        layer = Image.new("RGBA", (N, N), (0, 0, 0, 0))
        ImageDraw.Draw(layer).text((300 * S, 296 * S), "커모", font=font(160), fill=WHITE + (255,), anchor="mm")
        layer = layer.transform(layer.size, Image.AFFINE, (1, 0.15, -0.15 * 300 * S, 0, 1, 0), resample=Image.BICUBIC)
        im.paste(layer, (0, 0), layer)
        return im
    d = ImageDraw.Draw(im)
    layer = Image.new("RGBA", (N, N), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.text((300 * S, 215 * S), "커머스의", font=font(100), fill=fg + (255,), anchor="mm")
    md.polygon([(135 * S, 285 * S), (490 * S, 285 * S), (475 * S, 400 * S), (120 * S, 400 * S)], fill=255)
    paint(im, m)
    ld.text((305 * S, 340 * S), "모든 것", font=font(100), fill=WHITE + (255,), anchor="mm")
    layer = layer.transform(layer.size, Image.AFFINE, (1, 0.15, -0.15 * 300 * S, 0, 1, 0), resample=Image.BICUBIC)
    im.paste(layer, (0, 0), layer)
    return im


CONCEPTS = [
    ("G1. 형광펜", "박스 대신 비스듬히 그은 형광펜. 손으로 밑줄 긋는 느낌", g1),
    ("G2. 그라데이션 글자", "박스 없이 '모든 것' 글자 자체에 그라데이션", g2),
    ("G3. 검색창", "검색창에 입력 중인 모습. 커서가 깜빡이는 느낌", g3),
    ("G4. 뷰파인더", "네 모서리 프레임. '초점을 맞춰 본다'는 분석 느낌", g4),
    ("G5. 앱 아이콘형", "그라데이션 사각 아이콘 + 한 줄 워드마크 분리", g5),
    ("G6. 기울어진 띠", "기존 박스를 사선으로. 속도감·에너지", g6),
]


def make_board():
    global GRAD
    GRAD = grad()
    tw, pad, head = 420, 36, 80
    cols = 3
    rows = 2
    cell_w = tw * 2 + 20
    cell_h = head + tw + 130
    W = pad + cols * (cell_w + pad)
    H = pad + rows * cell_h
    board = Image.new("RGB", (W, H), (255, 255, 255))
    bd = ImageDraw.Draw(board)
    lab = ImageFont.truetype(SANS, 28); lab.set_variation_by_axes([800])
    sub = ImageFont.truetype(MALGUN, 18)
    for i, (name, note, fn) in enumerate(CONCEPTS):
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
        key = name.split(".")[0]
        light.resize((1000, 1000), Image.LANCZOS).save(os.path.join(HERE, f"v3-{key}-light.png"))
        dark.resize((1000, 1000), Image.LANCZOS).save(os.path.join(HERE, f"v3-{key}-dark.png"))
        icon.resize((1000, 1000), Image.LANCZOS).save(os.path.join(HERE, f"v3-{key}-icon.png"))
    out = os.path.join(HERE, "v3-compare.png")
    board.save(out)
    print("ok")


if __name__ == "__main__":
    make_board()
