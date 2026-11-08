"""최종 로고(다듬은 K-2) 프로필 세트 → assets/brand/logo/

· commerce-logo-dark / light: 브런치, 네이버 프리미엄콘텐츠, 인스타, 스레드
· commerce-logo-openchat-dark / light: 카카오 오픈채팅방 (말풍선 버전)
· profile-preview.png: 밝은/어두운 화면, 원형/카카오 둥근 네모, 크기별 미리보기
"""
import os
from PIL import Image, ImageDraw, ImageFont
import render_logos as R
from render_k2_refine import refined

OUT = os.path.join(os.path.dirname(R.HERE), "logo")
os.makedirs(OUT, exist_ok=True)
DARK = {"bg": (0x11, 0x11, 0x11), "fg": (255, 255, 255)}
LIGHT = {"bg": (255, 255, 255), "fg": (0x11, 0x11, 0x11)}
SIZE, FIT = 1000, 0.80  # 글자 덩어리 대각선이 지름의 80%까지만


def profile(theme, bubble=False):
    mark = refined(fg=theme["fg"], bubble=bubble)
    mark = mark.crop(mark.getbbox())
    w, h = mark.size
    k = FIT * SIZE / (w ** 2 + h ** 2) ** 0.5
    mark = mark.resize((round(w * k), round(h * k)), Image.LANCZOS)
    out = Image.new("RGB", (SIZE, SIZE), theme["bg"])
    out.paste(mark, ((SIZE - mark.width) // 2, (SIZE - mark.height) // 2), mark)
    return out


def shape_mask(size, kind):
    big = size * 4
    m = Image.new("L", (big, big), 0)
    md = ImageDraw.Draw(m)
    if kind == "circle":
        md.ellipse([0, 0, big - 1, big - 1], fill=255)
    else:  # 카카오톡 둥근 네모
        md.rounded_rectangle([0, 0, big - 1, big - 1], radius=int(big * 0.38), fill=255)
    return m.resize((size, size), Image.LANCZOS)


def preview(items):
    sizes = [160, 64, 36]
    col, pad = 260, 40
    lab = ImageFont.truetype(R.FONT_FALLBACK, 20)
    row_h = sum(s + 30 for s in sizes) + 60
    W, H = pad * 2 + col * len(items), pad + row_h * 2
    sheet = Image.new("RGB", (W, H), "#FFFFFF")
    sheet.paste(Image.new("RGB", (W, row_h), "#1C1C1E"), (0, pad + row_h))
    d = ImageDraw.Draw(sheet)
    for r, color in enumerate(("#111111", "#EEEEEE")):
        top = pad + row_h * r
        for i, (name, img, kind) in enumerate(items):
            cx = pad + col * i
            d.text((cx, top), name, font=lab, fill=color)
            y = top + 40
            for s in sizes:
                sheet.paste(img.resize((s, s), Image.LANCZOS), (cx + (200 - s) // 2, y), shape_mask(s, kind))
                y += s + 30
    return sheet


if __name__ == "__main__":
    files = {
        "commerce-logo-dark.png": profile(DARK),
        "commerce-logo-light.png": profile(LIGHT),
        "commerce-logo-openchat-dark.png": profile(DARK, bubble=True),
        "commerce-logo-openchat-light.png": profile(LIGHT, bubble=True),
    }
    for name, img in files.items():
        img.save(os.path.join(OUT, name))
    preview([
        ("SNS 프로필 (검정)", files["commerce-logo-dark.png"], "circle"),
        ("SNS 프로필 (흰색)", files["commerce-logo-light.png"], "circle"),
        ("오픈채팅 말풍선", files["commerce-logo-openchat-dark.png"], "squircle"),
        ("오픈채팅 기본형", files["commerce-logo-dark.png"], "squircle"),
    ]).save(os.path.join(OUT, "profile-preview.png"))
    print("done")
