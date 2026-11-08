"""로고 시안 3차: 2-A(하이라이트)·2-B(■ 기호) 계열 확장안."""
import os
from PIL import Image, ImageDraw
from render_logos import (
    HERE, S, INK, WHITE, GREY, CORAL, PINK, ORCHID, ACCENTS,
    font, text_width, draw_text, fill_rect, canvas, sheet, opt2a, opt2b,
)

STOPS = ACCENTS["grad"]["stops"]
THREE = [CORAL, PINK, ORCHID]
F_SIZE, TRACK = 84, -4


def fill_mask(img, mask, stops):
    """마스크 모양(말풍선 등)에 그라데이션을 채움."""
    box = mask.getbbox()
    layer = Image.new("RGB", img.size)
    fill_rect(layer, box, stops)
    img.paste(layer, (0, 0), mask)


def opt2g():
    """A + B: 세 색 네모 + 하이라이트."""
    img, d = canvas()
    f = font(F_SIZE)
    lh = F_SIZE * 1.05
    w2 = text_width("모든 것", f, TRACK) + 28 * S
    w = max(text_width("커머스의", f, TRACK), w2)
    h = (48 + lh + 10 + lh + 10) * S
    x, y = (500 * S - w) / 2, (500 * S - h) / 2
    for i, c in enumerate(THREE):
        sx = x + i * 36 * S
        fill_rect(img, [sx, y, sx + 28 * S, y + 28 * S], [c])
    y += 48 * S
    draw_text(d, x, y, "커머스의", f, WHITE, TRACK, lh)
    y2 = y + (lh + 10) * S
    fill_rect(img, [x, y2, x + w2, y2 + (lh + 10) * S], STOPS)
    draw_text(d, x + 12 * S, y2 + 2 * S, "모든 것", f, WHITE, TRACK, lh)
    return img


def opt2h():
    """글자마다 세 색 블록 (모·든·것)."""
    img, d = canvas()
    f = font(F_SIZE)
    lh = F_SIZE * 1.08
    blk, gap = 96, 8
    w = max(text_width("커머스의", f, TRACK), 3 * blk + 2 * gap)
    h = (lh + 14 + blk) * S
    x, y = (500 * S - w) / 2, (500 * S - h) / 2
    draw_text(d, x, y, "커머스의", f, WHITE, TRACK, lh)
    by = y + (lh + 14) * S
    for i, (ch, c) in enumerate(zip("모든것", THREE)):
        bx = x + i * (blk + gap) * S
        fill_rect(img, [bx, by, bx + blk * S, by + blk * S], [c])
        d.text((bx + blk * S / 2, by + blk * S / 2), ch, font=f, fill=WHITE, anchor="mm")
    return img


def opt2i():
    """블로그 소제목 ■ 그대로: 그라데이션 네모 하나 + 들여쓴 두 줄."""
    img, d = canvas()
    f = font(80)
    lh = 80 * 1.08
    sq, indent = 44, 64
    w = indent + max(text_width(t, f, TRACK) for t in ("커머스의", "모든 것")) / S
    h = 2 * lh
    x, y = (500 - w) / 2 * S, (500 - h) / 2 * S
    sy = y + (lh - sq) / 2 * S
    fill_rect(img, [x, sy, x + sq * S, sy + sq * S], STOPS)
    tx = x + indent * S
    draw_text(d, tx, y, "커머스의", f, WHITE, TRACK, lh)
    draw_text(d, tx, y + lh * S, "모든 것", f, WHITE, TRACK, lh)
    return img


def opt2j():
    """2-A 반전: 배경 그라데이션, 하이라이트는 검정."""
    img = Image.new("RGB", (500 * S, 500 * S))
    fill_rect(img, [0, 0, 500 * S, 500 * S], STOPS)
    d = ImageDraw.Draw(img)
    f = font(F_SIZE)
    lh = F_SIZE * 1.05
    w2 = text_width("모든 것", f, TRACK) + 28 * S
    w = max(text_width("커머스의", f, TRACK), w2)
    h = (lh + 10 + lh + 10) * S
    x, y = (500 * S - w) / 2, (500 * S - h) / 2
    draw_text(d, x, y, "커머스의", f, INK, TRACK, lh)
    y2 = y + (lh + 10) * S
    d.rectangle([x, y2, x + w2, y2 + (lh + 10) * S], fill=INK)
    draw_text(d, x + 12 * S, y2 + 2 * S, "모든 것", f, WHITE, TRACK, lh)
    return img


def opt2k():
    """2-B 변형: 네모 대신 키가 커지는 막대 세 개 (성장 차트)."""
    img, d = canvas()
    f = font(80)
    cap = font(13, 700)
    lh = 80 * 1.08
    bars = [20, 32, 44]
    w = max(text_width(t, f, TRACK) for t in ("커머스의", "모든 것"))
    h = (bars[-1] + 20 + 2 * lh + 20 + 18) * S
    x, y = (500 * S - w) / 2, (500 * S - h) / 2
    base = y + bars[-1] * S
    for i, (bh, c) in enumerate(zip(bars, THREE)):
        bx = x + i * 30 * S
        fill_rect(img, [bx, base - bh * S, bx + 22 * S, base], [c])
    y = base + 20 * S
    draw_text(d, x, y, "커머스의", f, WHITE, TRACK, lh)
    draw_text(d, x, y + lh * S, "모든 것", f, WHITE, TRACK, lh)
    draw_text(d, x, y + (2 * lh + 20) * S, "COMMERCE INSIGHT", cap, GREY, 4, 18)
    return img


def opt2l():
    """2-A 변형: 하이라이트를 말풍선으로 (오픈채팅·대화하는 블로그)."""
    img, d = canvas()
    f = font(F_SIZE)
    lh = F_SIZE * 1.05
    w2 = text_width("모든 것", f, TRACK) + 28 * S
    w = max(text_width("커머스의", f, TRACK), w2)
    tail = 22
    h = (lh + 10 + lh + 10 + tail) * S
    x, y = (500 * S - w) / 2, (500 * S - h) / 2
    draw_text(d, x, y, "커머스의", f, WHITE, TRACK, lh)
    y2 = y + (lh + 10) * S
    y3 = y2 + (lh + 10) * S
    mask = Image.new("L", img.size, 0)
    md = ImageDraw.Draw(mask)
    md.rounded_rectangle([x, y2, x + w2, y3], radius=14 * S, fill=255)
    md.polygon([(x + 26 * S, y3 - 2), (x + 62 * S, y3 - 2), (x + 26 * S, y3 + tail * S)], fill=255)
    fill_mask(img, mask, STOPS)
    draw_text(d, x + 12 * S, y2 + 2 * S, "모든 것", f, WHITE, TRACK, lh)
    return img


NEW = [
    ("2g", "2-G. A+B 합체", opt2g),
    ("2h", "2-H. 글자별 세 색", opt2h),
    ("2i", "2-I. 소제목 ■", opt2i),
    ("2j", "2-J. A 반전", opt2j),
    ("2k", "2-K. 성장 막대", opt2k),
    ("2l", "2-L. 말풍선", opt2l),
]

if __name__ == "__main__":
    rows = [("기존 후보", [("2-A. 하이라이트", opt2a(STOPS)), ("2-B. ■ 기호", opt2b(STOPS))])]
    imgs = []
    for key, name, fn in NEW:
        img = fn()
        img.save(os.path.join(HERE, f"logo-{key}-grad.png"))
        imgs.append((name, img))
    # 시트는 3열씩: 기존 2개 행 + 새 시안 2행
    rows[0][1].append(("", Image.new("RGB", (10, 10), "#D9E0E6")))
    rows += [("A 계열 확장", [imgs[0], imgs[3], imgs[5]]), ("B 계열 확장", [imgs[1], imgs[2], imgs[4]])]
    sheet(rows).save(os.path.join(HERE, "logo-compare-round3.png"))
    print("done")
