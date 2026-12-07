"""로고 v7: 사용자 레퍼런스 3장의 여러 스타일을 하나씩 옮겨 본 5종
낙서·물결은 제외(사용자 피드백). 검정 + 핑크 포인트, 미색 배경 유지
P1 아치 '모'(BRUNO, m museum)  P2 기울어진 블록(KINO FORUM)  P3 마침표(D.)
P4 도형 조합(For Arts Sake, Milan)  P5 핑크 태그(design and bloom)
"""
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(os.environ["LOCALAPPDATA"], "Microsoft", "Windows", "Fonts")
BLACK_F = os.path.join(FONTS, "Pretendard-Black.otf")
XB_F = os.path.join(FONTS, "Pretendard-ExtraBold.otf")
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


def R(v):
    return [c * S for c in v]


def stack_text(d, x, y, fg, size=40, gap=1.18, anchor="lm", font=BLACK_F):
    f = F(font, size)
    d.text((x * S, (y - size * gap / 2) * S), "커머스의", font=f, fill=fg, anchor=anchor)
    d.text((x * S, (y + size * gap / 2) * S), "모든 것", font=f, fill=fg, anchor=anchor)


def base(dark):
    bg, fg = (INK, PAPER) if dark else (PAPER, INK)
    im = Image.new("RGB", (N, N), bg)
    return im, ImageDraw.Draw(im), bg, fg


# P1. 아치 '모' — ㅁ을 가게 출입문 아치로 -------------------------------------
def arch_mo(d, x, y, u, fg, bg):
    d.ellipse(R([x, y, x + 6 * u, y + 6 * u]), fill=fg)
    d.rectangle(R([x, y + 3 * u, x + 6 * u, y + 5 * u]), fill=fg)
    d.ellipse(R([x + u, y + u, x + 5 * u, y + 5 * u]), fill=bg)
    d.rectangle(R([x + u, y + 3 * u, x + 5 * u, y + 4 * u]), fill=bg)
    d.rectangle(R([x, y + 4 * u, x + 6 * u, y + 5 * u]), fill=fg)
    d.rectangle(R([x - 1, y + 5 * u, x + 6 * u + 1, y + 6 * u + 1]), fill=bg)
    d.rectangle(R([x + 2.5 * u, y + 5 * u, x + 3.5 * u, y + 6 * u]), fill=fg)
    d.rectangle(R([x - 0.6 * u, y + 6 * u, x + 6.6 * u, y + 7 * u]), fill=PINK)


def p1(icon=False, dark=False):
    im, d, bg, fg = base(dark or icon)
    if icon:
        arch_mo(d, 300 - 3 * 36, 300 - 3.5 * 36, 36, fg, bg)
        return im
    u = 19
    arch_mo(d, 115, 300 - 3.5 * u, u, fg, bg)
    stack_text(d, 268, 300, fg, 44)
    return im


# P2. 기울어진 블록 ----------------------------------------------------------
def p2(icon=False, dark=False):
    im, d, bg, fg = base(dark)
    blk = PAPER if dark else INK
    txt = INK if dark else PAPER
    if icon:
        im, d, bg, fg = base(False)
        d.polygon(R([140, 150, 500, 150, 460, 450, 100, 450]), fill=INK)
        d.text((290 * S, 300 * S), "모", font=F(BLACK_F, 200), fill=PAPER, anchor="mm")
        d.rectangle(R([440, 165, 478, 203]), fill=PINK)
        return im
    d.polygon(R([150, 205, 470, 205, 440, 395, 120, 395]), fill=blk)
    f = F(BLACK_F, 58)
    d.text((168 * S, 268 * S), "커머스의", font=f, fill=txt, anchor="lm")
    d.text((158 * S, 336 * S), "모든 것", font=f, fill=txt, anchor="lm")
    d.rectangle(R([420, 218, 448, 246]), fill=PINK)
    return im


# P3. 마침표 -----------------------------------------------------------------
def p3(icon=False, dark=False):
    im, d, bg, fg = base(dark or icon)
    if icon:
        f = F(BLACK_F, 270)
        w = f.getlength("모") / S
        x = 300 - (w + 60) / 2
        d.text((x * S, 300 * S), "모", font=f, fill=fg, anchor="lm")
        bb = d.textbbox((x * S, 300 * S), "모", font=f, anchor="lm")
        r = 26
        cx, cy = bb[2] / S + 18 + r, bb[3] / S - r
        d.ellipse(R([cx - r, cy - r, cx + r, cy + r]), fill=PINK)
        return im
    f = F(BLACK_F, 66)
    s = "커머스의 모든 것"
    w = f.getlength(s) / S
    x = 300 - (w + 22) / 2
    d.text((x * S, 300 * S), s, font=f, fill=fg, anchor="lm")
    bb = d.textbbox((x * S, 300 * S), s, font=f, anchor="lm")
    r = 8
    cx, cy = bb[2] / S + 6 + r, bb[3] / S - r
    d.ellipse(R([cx - r, cy - r, cx + r, cy + r]), fill=PINK)
    return im


# P4. 도형 조합 — 네모·세모·동그라미·아치 = 모든 것 ----------------------------
def shapes(d, x, y, c, gap, fg):
    d.rectangle(R([x, y, x + c, y + c]), fill=fg)
    d.ellipse(R([x + c + gap, y, x + 2 * c + gap, y + c]), fill=PINK)
    y2 = y + c + gap
    d.polygon(R([x, y2 + c, x + c / 2, y2, x + c, y2 + c]), fill=fg)
    d.pieslice(R([x + c + gap, y2, x + 2 * c + gap, y2 + 2 * c]), 180, 360, fill=fg)
    d.rectangle(R([x + c + gap, y2 + c - 0.5, x + 2 * c + gap, y2 + c]), fill=fg)


def p4(icon=False, dark=False):
    im, d, bg, fg = base(dark)
    if icon:
        im, d, bg, fg = base(False)
        c, g = 120, 22
        shapes(d, 300 - c - g / 2, 300 - c - g / 2 + c / 4, c, g, fg)
        return im
    c, g = 46, 9
    shapes(d, 120, 300 - c - g / 2 + c / 4, c, g, fg)
    stack_text(d, 245, 300, fg, 44)
    return im


# P5. 핑크 태그 --------------------------------------------------------------
def tag(im, cx, cy, s, size, angle):
    f = F(XB_F, size)
    tw_ = f.getlength(s) / S
    w, h = tw_ + size * 0.9, size * 1.45
    lay = Image.new("RGBA", (int(w * S), int(h * S)), (0, 0, 0, 0))
    ld = ImageDraw.Draw(lay)
    ld.rounded_rectangle([0, 0, w * S - 1, h * S - 1], radius=int(h * S / 2), fill=PINK + (255,))
    ld.text((w * S / 2, h * S / 2), s, font=f, fill=WHITE + (255,), anchor="mm")
    lay = lay.rotate(angle, resample=Image.BICUBIC, expand=True)
    im.paste(lay, (int(cx * S - lay.width / 2), int(cy * S - lay.height / 2)), lay)


def p5(icon=False, dark=False):
    im, d, bg, fg = base(dark or icon)
    if icon:
        f = F(BLACK_F, 128)
        d.text((280 * S, 236 * S), "커머스", font=f, fill=fg, anchor="mm")
        d.text((280 * S, 378 * S), "모든 것", font=f, fill=fg, anchor="mm")
        tag(im, 478, 236, "의", 54, 10)
        return im
    f = F(BLACK_F, 92)
    d.text((300 * S, 248 * S), "커머스", font=f, fill=fg, anchor="mm")
    d.text((300 * S, 352 * S), "모든 것", font=f, fill=fg, anchor="mm")
    tag(im, 430, 300, "의", 34, 10)
    return im


CONCEPTS = [
    ("P1. 아치 '모'", "ㅁ을 가게 출입문 아치로, ㅗ는 핑크 매대. 'BRUNO', 'm museum' 참고", p1),
    ("P2. 기울어진 블록", "검정 사선 블록에 흰 글자. 'KINO FORUM' 참고. 속도감 + 단단함", p2),
    ("P3. 마침표", "이름 끝에 핑크 마침표 하나. 'D.' 참고. 커머스 이슈를 정리해 준다", p3),
    ("P4. 도형 조합", "네모·세모·동그라미·아치 = 모든 것. 'For Arts Sake' 참고", p4),
    ("P5. 핑크 태그", "'의'만 핑크 태그로 기울여 붙임. 'design and bloom' 참고", p5),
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
            im.resize((1000, 1000), Image.LANCZOS).save(os.path.join(HERE, f"v7-{key}-{nm}.png"))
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
    board.save(os.path.join(HERE, "v7-compare.png"))
    print("ok", board.size)


if __name__ == "__main__":
    make_board()
