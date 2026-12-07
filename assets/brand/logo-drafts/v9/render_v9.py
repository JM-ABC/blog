"""로고 v9: I2(쇼핑백+렌즈) 다듬기 + I4(워드마크)에 히어로 컬러
- 쇼핑백 4종: 테이퍼 백 / 외곽선 백 / 핑크 손잡이 / 렌즈 손잡이
- 가로 로고는 가로형 캔버스(1200x400)에 실제 비율로 그려 글씨가 작아 보이지 않게
- 워드마크: '커머스'만 굵게, '의 모든 것' 가늘게, 영문 COMMERCE INSIGHT 키움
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
S = 3


def F(path, px):
    return ImageFont.truetype(path, int(px * S))


def R(v):
    return [c * S for c in v]


def canvas(w, h, bg):
    im = Image.new("RGB", (w * S, h * S), bg)
    return im, ImageDraw.Draw(im)


def down(im):
    return im.resize((im.width // S, im.height // S), Image.LANCZOS)


# 쇼핑백 4종 (x, y = 손잡이 위 기준 왼쪽 위, w = 몸통 너비) ----------------------
def handle_arch(d, cx, top, hw, th, col, bg):
    d.ellipse(R([cx - hw / 2, top, cx + hw / 2, top + hw]), fill=col)
    d.ellipse(R([cx - hw / 2 + th, top + th, cx + hw / 2 - th, top + hw - th]), fill=bg)


def bag_taper(d, x, y, w, fg, bg):
    """B1. 아래로 살짝 넓어지는 몸통 + 두꺼운 아치 손잡이 + 핑크 렌즈"""
    th = w * 0.11
    hw = w * 0.5
    cx = x + w / 2
    body_top = y + hw * 0.42
    h = w * 0.86
    handle_arch(d, cx, y, hw, th, fg, bg)
    ins = w * 0.07
    d.polygon(R([x + ins, body_top, x + w - ins, body_top, x + w, body_top + h, x, body_top + h]), fill=fg)
    r = w * 0.17
    cy = body_top + h * 0.56
    d.ellipse(R([cx - r, cy - r, cx + r, cy + r]), fill=PINK)


def bag_outline(d, x, y, w, fg, bg):
    """B2. 굵은 외곽선 한 줄로 그린 백 + 안쪽 핑크 렌즈"""
    th = w * 0.105
    hw = w * 0.46
    cx = x + w / 2
    body_top = y + hw * 0.42
    h = w * 0.84
    handle_arch(d, cx, y, hw, th, fg, bg)
    rad = w * 0.12
    d.rounded_rectangle(R([x, body_top, x + w, body_top + h]), radius=rad * S, fill=fg)
    d.rounded_rectangle(R([x + th, body_top + th, x + w - th, body_top + h - th]), radius=max(1, (rad - th)) * S, fill=bg)
    r = w * 0.15
    cy = body_top + h * 0.55
    d.ellipse(R([cx - r, cy - r, cx + r, cy + r]), fill=PINK)


def bag_pink_handle(d, x, y, w, fg, bg):
    """B3. 손잡이를 히어로 컬러로, 렌즈는 몸통을 뚫은 구멍"""
    th = w * 0.12
    hw = w * 0.52
    cx = x + w / 2
    body_top = y + hw * 0.42
    h = w * 0.84
    handle_arch(d, cx, y, hw, th, PINK, bg)
    d.rounded_rectangle(R([x, body_top, x + w, body_top + h]), radius=w * 0.06 * S, fill=fg)
    r = w * 0.17
    cy = body_top + h * 0.55
    d.ellipse(R([cx - r, cy - r, cx + r, cy + r]), fill=bg)
    r2 = r * 0.42
    d.ellipse(R([cx - r2, cy - r2, cx + r2, cy + r2]), fill=PINK)


def bag_lens_handle(d, x, y, w, fg, bg):
    """B4. 손잡이 자체가 렌즈(핑크 고리). 쇼핑백이면서 돋보기"""
    cx = x + w / 2
    rr = w * 0.3
    th = w * 0.11
    ccy = y + rr
    d.ellipse(R([cx - rr, ccy - rr, cx + rr, ccy + rr]), fill=PINK)
    d.ellipse(R([cx - rr + th, ccy - rr + th, cx + rr - th, ccy + rr - th]), fill=bg)
    body_top = ccy + rr * 0.35
    h = w * 0.78
    d.rounded_rectangle(R([x, body_top, x + w, body_top + h]), radius=w * 0.06 * S, fill=fg)


BAGS = [
    ("B1. 테이퍼 백", "아래로 살짝 넓어지는 몸통. 가장 정돈된 기본형", bag_taper),
    ("B2. 외곽선 백", "굵은 선 하나로 그린 백. 가볍고 세련됨", bag_outline),
    ("B3. 핑크 손잡이", "손잡이에 히어로 컬러, 렌즈는 몸통을 뚫은 구멍", bag_pink_handle),
    ("B4. 렌즈 손잡이", "손잡이가 곧 렌즈(돋보기). 쇼핑백 + 들여다봄을 한 모양에", bag_lens_handle),
]


def bag_bbox_h(w):
    return w * 1.12


# 워드마크 -------------------------------------------------------------------
def wordmark(d, x, y, size, fg, sub_col, hero=None):
    """y = 한글 기준선. hero가 있으면 '커머스'를 그 색으로"""
    fb, fl = F(BLACK_F, size), F(LIGHT_F, size)
    w1 = fb.getlength("커머스") / S
    d.text((x * S, y * S), "커머스", font=fb, fill=hero or fg, anchor="ls")
    d.text(((x + w1) * S, y * S), "의 모든 것", font=fl, fill=fg, anchor="ls")
    fe = F(SEMI_F, size * 0.34)
    tr = size * 0.1
    ex = x + 2
    for ch in "COMMERCE INSIGHT":
        d.text((ex * S, (y + size * 0.62) * S), ch, font=fe, fill=sub_col, anchor="lm")
        ex += fe.getlength(ch) / S + tr
    return w1 + fl.getlength("의 모든 것") / S


def lockup(bag_fn, dark, hero_text=False):
    bg, fg = (INK, PAPER) if dark else (PAPER, INK)
    sub = (165, 160, 152) if dark else (125, 120, 112)
    im, d = canvas(1200, 400, bg)
    bw = 130
    by = 200 - bag_bbox_h(bw) / 2
    bag_fn(d, 120, by, bw, fg, bg)
    wordmark(d, 300, 226, 92, fg, sub, PINK if hero_text else None)
    return down(im)


def wordmark_only(dark, mode):
    """I4 + 히어로 컬러. mode: 'pink_text' / 'pink_bg'"""
    if mode == "pink_bg":
        bg, fg, sub = PINK, INK, (60, 30, 45)
    else:
        bg, fg = (INK, PAPER) if dark else (PAPER, INK)
        sub = (165, 160, 152) if dark else (125, 120, 112)
    im, d = canvas(1200, 400, bg)
    size = 108
    fb, fl = F(BLACK_F, size), F(LIGHT_F, size)
    w = (fb.getlength("커머스") + fl.getlength("의 모든 것")) / S
    wordmark(d, 600 - w / 2, 222, size, fg, sub, PINK if mode == "pink_text" else None)
    return down(im)


def icon(fn_or_mode, bg, fg):
    im, d = canvas(600, 600, bg)
    if callable(fn_or_mode):
        bw = 270
        fn_or_mode(d, 300 - bw / 2, 300 - bag_bbox_h(bw) / 2 - 8, bw, fg, bg)
    else:
        f = F(BLACK_F, 168)
        d.text((300 * S, 300 * S), "커머스", font=f, fill=fg, anchor="mm")
    return down(im)


def circle(img, sz):
    mk = Image.new("L", (sz * 4, sz * 4), 0)
    ImageDraw.Draw(mk).ellipse([0, 0, sz * 4, sz * 4], fill=255)
    return img.resize((sz, sz), Image.LANCZOS), mk.resize((sz, sz), Image.LANCZOS)


def make_board():
    W, pad = 1240, 40
    lab = ImageFont.truetype(BLACK_F, 30)
    big = ImageFont.truetype(BLACK_F, 38)
    sub = ImageFont.truetype(MED_F, 19)
    board = Image.new("RGB", (W, 4300), WHITE)
    bd = ImageDraw.Draw(board)
    y = pad

    # 1) 쇼핑백 4종: 큰 심볼(검정 배경/핑크 배경) + 작은 크기
    bd.text((pad, y), "① 쇼핑백 다듬기 4종", font=big, fill=INK)
    y += 64
    cw = (W - pad * 2 - 30) // 2
    list_icons = []
    for i, (name, note, fn) in enumerate(BAGS):
        c, r = i % 2, i // 2
        x = pad + c * (cw + 30)
        yy = y + r * 400
        bd.text((x, yy), name, font=lab, fill=INK)
        bd.text((x, yy + 42), note, font=sub, fill=(100, 100, 100))
        ic_dark = icon(fn, INK, PAPER)
        ic_paper = icon(fn, PAPER, INK)
        for k, (ic, sz, dx, dy) in enumerate([(ic_dark, 200, 0, 0), (ic_paper, 200, 215, 0)]):
            im, mk = circle(ic, sz)
            board.paste(im, (x + dx, yy + 84 + dy), mk)
        for k, sz in enumerate([64, 40]):
            im, mk = circle(ic_dark, sz)
            board.paste(im, (x + 440 + k * 80, yy + 84 + (200 - sz) // 2), mk)
        key = name.split(".")[0]
        ic_dark.save(os.path.join(HERE, f"v9-{key}-icon-dark.png"))
        ic_paper.save(os.path.join(HERE, f"v9-{key}-icon-paper.png"))
        list_icons.append((name, ic_dark))
    y += 2 * 400 + 10

    # 2) 가로 로고: 실제 비율, 글씨 크게 (B4·B1로 예시)
    bd.text((pad, y), "② 가로 로고 (실제 비율 3:1, 글씨 키움)", font=big, fill=INK)
    y += 64
    lw = W - pad * 2
    lh = lw // 3
    for name, fn, dark, hero in [("B4 + 기본", bag_lens_handle, False, False),
                                 ("B4 + 어두운 배경", bag_lens_handle, True, False),
                                 ("B1 + '커머스' 핑크", bag_taper, False, True)]:
        img = lockup(fn, dark, hero)
        board.paste(img.resize((lw, lh), Image.LANCZOS), (pad, y))
        bd.rectangle([pad, y, pad + lw - 1, y + lh - 1], outline=(225, 225, 225))
        bd.text((pad + 14, y + 10), name, font=ImageFont.truetype(MED_F, 16), fill=(150, 150, 150))
        img.save(os.path.join(HERE, f"v9-lockup-{name.split(' ')[0]}-{'dark' if dark else ('hero' if hero else 'light')}.png"))
        y += lh + 18
    y += 20

    # 3) I4 워드마크 + 히어로 컬러
    bd.text((pad, y), "③ 워드마크만 + 히어로 컬러", font=big, fill=INK)
    y += 64
    hw_ = (lw - 20) // 2
    hh = hw_ // 3
    for k, (nm, dark, mode) in enumerate([("'커머스'만 핑크", False, "pink_text"), ("'커머스'만 핑크 (어두운)", True, "pink_text")]):
        img = wordmark_only(dark, mode)
        board.paste(img.resize((hw_, hh), Image.LANCZOS), (pad + k * (hw_ + 20), y))
        bd.rectangle([pad + k * (hw_ + 20), y, pad + k * (hw_ + 20) + hw_ - 1, y + hh - 1], outline=(225, 225, 225))
        img.save(os.path.join(HERE, f"v9-wordmark-{'dark' if dark else 'light'}.png"))
    y += hh + 18
    img = wordmark_only(False, "pink_bg")
    board.paste(img.resize((hw_, hh), Image.LANCZOS), (pad, y))
    img.save(os.path.join(HERE, "v9-wordmark-pinkbg.png"))
    bd.text((pad + hw_ + 30, y + 20), "핑크 배경 버전 (카드뉴스·썸네일용)", font=sub, fill=(100, 100, 100))
    wi1 = icon("text", INK, PINK)
    wi2 = icon("text", PINK, INK)
    for k, ic in enumerate([wi1, wi2]):
        im, mk = circle(ic, 110)
        board.paste(im, (pad + hw_ + 30 + k * 130, y + 60), mk)
    list_icons.append(("I4 워드마크 (핑크 글자)", wi1))
    list_icons.append(("I4 워드마크 (핑크 배경)", wi2))
    y += hh + 40

    # 4) 실제 목록 크기
    bd.text((pad, y), "④ 실제로 보이는 크기 (목록 아이콘 지름 52px)", font=big, fill=INK)
    y += 64
    cur = Image.open(os.path.join(HERE, "..", "..", "logo", "commerce-logo-dark.png")).convert("RGB")
    rows = [("지금 로고", cur)] + list_icons
    for k, (nm, ic) in enumerate(rows):
        cc, r = k % 2, k // 2
        x = pad + cc * (lw // 2 + 10)
        yy = y + r * 116
        bd.rounded_rectangle([x, yy, x + lw // 2 - 10, yy + 100], radius=14, fill=(248, 247, 244))
        im, mk = circle(ic, 52)
        board.paste(im, (x + 22, yy + 24), mk)
        bd.text((x + 92, yy + 26), "커머스의 모든 것", font=ImageFont.truetype(BOLD_F, 20), fill=INK)
        bd.text((x + 92, yy + 56), nm, font=ImageFont.truetype(MED_F, 16), fill=(130, 130, 130))
    y += ((len(rows) + 1) // 2) * 116 + 20
    board = board.crop((0, 0, W, y))
    board.save(os.path.join(HERE, "v9-compare.png"))
    print("ok", board.size)


if __name__ == "__main__":
    make_board()
