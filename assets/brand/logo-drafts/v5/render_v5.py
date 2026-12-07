"""로고 v5: '믿을 만한 분석' 방향. 단색 하나 + 이름 의미를 담은 형태 3종 x 색 2종(남색, 빨강)
1. 와일드카드 *  2. 격자 한 칸  3. 단색 블록(정기 간행물)
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(os.environ["LOCALAPPDATA"], "Microsoft", "Windows", "Fonts")
PRET = os.path.join(FONTS, "Pretendard-ExtraBold.otf")
PRET_B = os.path.join(FONTS, "Pretendard-Bold.otf")
PRET_M = os.path.join(FONTS, "Pretendard-Medium.otf")
SERIF = r"C:\Windows\Fonts\NotoSerifKR-VF.ttf"
MALGUN = r"C:\Windows\Fonts\malgun.ttf"

INK = (17, 17, 17)
WHITE = (255, 255, 255)
GRAY = (120, 120, 120)
PAPER = (250, 248, 244)
COLORS = {"navy": (18, 38, 82), "red": (196, 22, 44)}
S = 3
N = 600 * S


def F(path, px, w=None):
    f = ImageFont.truetype(path, int(px * S))
    if w:
        f.set_variation_by_axes([w])
    return f


def text(d, xy, s, f, fill, anchor="mm"):
    d.text((xy[0] * S, xy[1] * S), s, font=f, fill=fill, anchor=anchor)


def tw(s, f):
    b = f.getbbox(s)
    return (b[2] - b[0]) / S


def tint(c, a):
    """흰색과 섞은 연한 색"""
    return tuple(int(255 + (c[i] - 255) * a) for i in range(3))


# 와일드카드 * ---------------------------------------------------------
def asterisk(d, cx, cy, r, w, fill):
    for k in range(6):
        a = math.radians(90 + k * 60)
        dx, dy = math.cos(a), -math.sin(a)
        px, py = -dy, dx
        x1, y1 = cx + dx * r, cy + dy * r
        pts = [(cx + px * w / 2, cy + py * w / 2), (x1 + px * w / 2, y1 + py * w / 2),
               (x1 - px * w / 2, y1 - py * w / 2), (cx - px * w / 2, cy - py * w / 2)]
        d.polygon([(x * S, y * S) for x, y in pts], fill=fill)
        d.ellipse([(x1 - w / 2) * S, (y1 - w / 2) * S, (x1 + w / 2) * S, (y1 + w / 2) * S], fill=fill)


def c1(color, icon=False):
    if icon:
        im = Image.new("RGB", (N, N), color)
        d = ImageDraw.Draw(im)
        asterisk(d, 300, 300, 165, 62, WHITE)
        return im
    im = Image.new("RGB", (N, N), WHITE)
    d = ImageDraw.Draw(im)
    f = F(PRET, 66)
    w = tw("커머스의 모든 것", f)
    x0 = 300 - w / 2 - 30
    text(d, (x0, 300), "커머스의 모든 것", f, INK, "lm")
    asterisk(d, x0 + w + 34, 268, 26, 11, color)
    text(d, (300, 378), "COMMERCE INSIGHT", F(PRET_B, 22), GRAY)
    return im


# 격자 한 칸 -----------------------------------------------------------
def grid(d, x, y, cell, gap, on, base, hit):
    for r in range(3):
        for c in range(3):
            x0, y0 = x + c * (cell + gap), y + r * (cell + gap)
            d.rectangle([x0 * S, y0 * S, (x0 + cell) * S, (y0 + cell) * S], fill=hit if (r, c) == on else base)


def c2(color, icon=False):
    if icon:
        im = Image.new("RGB", (N, N), color)
        d = ImageDraw.Draw(im)
        base = tuple(int(color[i] + (255 - color[i]) * 0.22) for i in range(3))
        grid(d, 150, 150, 90, 15, (0, 2), base, WHITE)
        return im
    im = Image.new("RGB", (N, N), WHITE)
    d = ImageDraw.Draw(im)
    grid(d, 70, 245, 30, 6, (0, 2), tint(color, 0.18), color)
    text(d, (190, 280), "커머스의 모든 것", F(PRET, 54), INK, "lm")
    text(d, (192, 335), "COMMERCE INSIGHT", F(PRET_B, 19), GRAY, "lm")
    return im


# 단색 블록 (정기 간행물) -----------------------------------------------
def c3(color, icon=False):
    if icon:
        im = Image.new("RGB", (N, N), color)
        d = ImageDraw.Draw(im)
        text(d, (300, 225), "커머스의", F(SERIF, 120, 900), WHITE)
        text(d, (300, 375), "모든 것", F(SERIF, 120, 900), WHITE)
        return im
    im = Image.new("RGB", (N, N), WHITE)
    d = ImageDraw.Draw(im)
    d.rectangle([150 * S, 150 * S, 450 * S, 450 * S], fill=color)
    text(d, (300, 258), "커머스의", F(SERIF, 66, 900), WHITE)
    text(d, (300, 340), "모든 것", F(SERIF, 66, 900), WHITE)
    return im


CONCEPTS = [
    ("1. 와일드카드 *", "검색에서 *는 '전부'라는 뜻. 이름 '모든 것'을 기호 하나로", c1),
    ("2. 격자 한 칸", "커머스 전체(9칸)를 펼쳐 놓고, 이번 주에 볼 한 칸을 짚는다", c2),
    ("3. 단색 블록", "매주 나오는 정기 간행물. 색 하나와 네모 하나로 끝", c3),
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
    list_h = 560
    H = pad + row_h * 3 + list_h
    board = Image.new("RGB", (W, H), WHITE)
    bd = ImageDraw.Draw(board)
    lab = ImageFont.truetype(PRET, 30)
    sub = ImageFont.truetype(PRET_M, 19)
    small = ImageFont.truetype(PRET_M, 16)
    icons = []
    for i, (name, note, fn) in enumerate(CONCEPTS):
        x, y = pad, pad + i * row_h
        bd.text((x, y), name, font=lab, fill=INK)
        bd.text((x, y + 44), note, font=sub, fill=(100, 100, 100))
        key = name.split(".")[0]
        for j, (cname, col) in enumerate(COLORS.items()):
            lock = fn(col)
            board.paste(lock.resize((t, t), Image.LANCZOS), (x + j * (t + 20), y + head))
            bd.rectangle([x + j * (t + 20), y + head, x + j * (t + 20) + t - 1, y + head + t - 1], outline=(225, 225, 225))
            ic = fn(col, icon=True)
            lock.resize((1000, 1000), Image.LANCZOS).save(os.path.join(HERE, f"v5-{key}-{cname}.png"))
            ic.resize((1000, 1000), Image.LANCZOS).save(os.path.join(HERE, f"v5-{key}-{cname}-icon.png"))
            icons.append((f"{name.split('. ')[1]} ({'남색' if cname == 'navy' else '빨강'})", ic))
            ix = x + 2 * (t + 20) + 20
            iy = y + head + 30 + j * 175
            for k, sz in enumerate([120, 56, 32]):
                im, mk = circle(ic, sz)
                board.paste(im, (ix + [0, 145, 225][k], iy + (120 - sz) // 2), mk)
    # 실제 크기 비교: 채팅 목록처럼 보이게
    ly = pad + row_h * 3
    bd.text((pad, ly), "실제로 보이는 크기 (오픈채팅·블로그 목록, 아이콘 지름 52px)", font=lab, fill=INK)
    cur = Image.open(os.path.join(HERE, "..", "..", "logo", "commerce-logo-dark.png")).convert("RGB")
    rows = [("지금 로고", cur)] + icons
    for k, (nm, ic) in enumerate(rows):
        c, r = k % 2, k // 2
        x = pad + c * (row_w // 2)
        y = ly + 60 + r * 118
        bd.rounded_rectangle([x, y, x + row_w // 2 - 20, y + 100], radius=14, fill=PAPER)
        im, mk = circle(ic, 52)
        board.paste(im, (x + 22, y + 24), mk)
        bd.text((x + 92, y + 26), "커머스의 모든 것", font=ImageFont.truetype(PRET_B, 20), fill=INK)
        bd.text((x + 92, y + 56), nm, font=small, fill=(130, 130, 130))
    board.save(os.path.join(HERE, "v5-compare.png"))
    print("ok", board.size)


if __name__ == "__main__":
    make_board()
