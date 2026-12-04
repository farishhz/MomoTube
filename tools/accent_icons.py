"""Generates velvety smooth Apple iOS-style MomoTube app icons for Desktop & Android.

    python tools/accent_icons.py

Reads the studio Momo masters in assets/brand/ and writes:
- assets/logo.png (512x512 smooth Apple iOS squircle, 4x supersampled anti-aliasing)
- assets/logo-dark.png (512x512 Apple Dark Mode squircle)
- assets/logo.svg (scalable SVG wrapper around the smooth studio squircle)
- assets/momotube.ico & assets/momotube-dark.ico (multi-size 16..256)
- assets/accent/<rrggbb>.png (256x256) and assets/accent/<rrggbb>.ico
- mobile/android/assets/logo.png (512x512 smooth squircle for Slint UI)
- mobile/android/google-play/src/main/res/ (Android Adaptive Icon + smooth rounded mipmaps)
"""
import base64
import colorsys
import io
import math
import os
from PIL import Image, ImageDraw, ImageFilter

ACCENTS = [0xFF0033, 0xF0307E, 0xAB47BC, 0x3EA6FF, 0x00BFA5, 0x2BA640, 0xFFA000]
BRAND = 0xFF0033
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
ASSETS = os.path.join(REPO, "assets")
BRAND_DIR = os.path.join(ASSETS, "brand")
OUT = os.path.join(ASSETS, "accent")
ANDROID_ASSETS = os.path.join(REPO, "mobile", "android", "assets")
ANDROID_RES = os.path.join(REPO, "mobile", "android", "google-play", "src", "release", "res")
S = 1024


def rgb(c):
    return ((c >> 16) & 255, (c >> 8) & 255, c & 255)


def hsl_shift(c, dh, sk, lk):
    r, g, b = (x / 255 for x in rgb(c))
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    h = (h + dh / 360.0) % 1.0
    s = max(0.0, min(1.0, s * sk))
    l = max(0.0, min(1.0, l * lk))
    r, g, b = colorsys.hls_to_rgb(h, l, s)
    return (round(r * 255), round(g * 255), round(b * 255))


def stops(accent):
    if accent == BRAND:
        return [rgb(0xF62841), rgb(0xE30A16), rgb(0xAD061A)]
    return [hsl_shift(accent, -10, 1.0, 1.15), rgb(accent), hsl_shift(accent, 22, 0.95, 0.68)]


def lerp(a, b, t):
    return tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))


def gradient(st):
    g = 128
    img = Image.new("RGB", (g, g))
    px = img.load()
    for y in range(g):
        for x in range(g):
            t = (x + y) / (2 * (g - 1))
            px[x, y] = lerp(st[0], st[1], t / 0.5) if t < 0.5 else lerp(st[1], st[2], (t - 0.5) / 0.5)
    return img.resize((S, S), Image.BILINEAR)


def ios_squircle_mask(size=S, inset=28, power=3.9):
    """Smooth Apple iOS continuous superellipse squircle mask (4x supersampled)."""
    ss = 4
    big = size * ss
    pts = []
    cx = cy = big / 2.0
    rx = ry = (big / 2.0) - inset * ss
    steps = 720
    for i in range(steps):
        theta = 2.0 * math.pi * i / steps
        ct, st = math.cos(theta), math.sin(theta)
        x = cx + rx * (abs(ct) ** (2.0 / power)) * (1 if ct >= 0 else -1)
        y = cy + ry * (abs(st) ** (2.0 / power)) * (1 if st >= 0 else -1)
        pts.append((x, y))
    mask_hi = Image.new("L", (big, big), 0)
    ImageDraw.Draw(mask_hi).polygon(pts, fill=255)
    mask = mask_hi.resize((size, size), Image.LANCZOS)
    pts_1x = [(x / ss, y / ss) for x, y in pts[::2]]
    return mask, pts_1x


def circle_mask(size=S, inset=28):
    ss = 4
    big = size * ss
    m = Image.new("L", (big, big), 0)
    pad = inset * ss
    ImageDraw.Draw(m).ellipse((pad, pad, big - pad, big - pad), fill=255)
    return m.resize((size, size), Image.LANCZOS)


def apply_ios_finish(base_rgba, mask, pts, rim_alpha=44):
    """Masks into a velvety Apple iOS squircle with subtle top specular rim."""
    out = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    out.paste(base_rgba, (0, 0), mask)

    rim = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(rim).polygon(pts, outline=(255, 255, 255, rim_alpha), width=5)
    rim = Image.composite(rim, Image.new("RGBA", (S, S), (0, 0, 0, 0)), mask)
    out.alpha_composite(rim)
    return out


def make_accent_icon(accent, crimson_master, momo_cutout, mask, pts):
    if accent == BRAND:
        return apply_ios_finish(crimson_master, mask, pts, rim_alpha=44)

    bg = gradient(stops(accent)).convert("RGBA")
    alpha = momo_cutout.split()[3]
    shadow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    shadow_alpha = alpha.point(lambda v: int(v * 0.28)).filter(ImageFilter.GaussianBlur(18))
    shadow.paste((12, 8, 16, 255), (0, 14), shadow_alpha)
    bg.alpha_composite(shadow)
    bg.alpha_composite(momo_cutout)
    return apply_ios_finish(bg, mask, pts, rim_alpha=48)


def write_svg_wrapper(png_img, svg_path):
    buf = io.BytesIO()
    png_img.resize((512, 512), Image.LANCZOS).save(buf, format="PNG", optimize=True)
    b64 = base64.b64encode(buf.getvalue()).decode("ascii")
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512" '
        'role="img" aria-label="MomoTube logo">\n'
        f'  <image width="512" height="512" href="data:image/png;base64,{b64}"/>\n'
        '</svg>\n'
    )
    with open(svg_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(svg)


def write_android_launcher_icons(squircle_brand, crimson_master, momo_cutout):
    # 1. In-app Slint UI logo (smooth velvety squircle)
    os.makedirs(ANDROID_ASSETS, exist_ok=True)
    squircle_brand.resize((512, 512), Image.LANCZOS).save(
        os.path.join(ANDROID_ASSETS, "logo.png"), optimize=True
    )

    # 2. Android Adaptive Icon XML + safe-zone foreground + crimson gradient background
    anydpi = os.path.join(ANDROID_RES, "mipmap-anydpi-v26")
    drawable_dir = os.path.join(ANDROID_RES, "drawable")
    drawable_xxxhdpi = os.path.join(ANDROID_RES, "drawable-xxxhdpi")
    os.makedirs(anydpi, exist_ok=True)
    os.makedirs(drawable_dir, exist_ok=True)
    os.makedirs(drawable_xxxhdpi, exist_ok=True)

    adaptive_xml = """<?xml version="1.0" encoding="utf-8"?>
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
    <background android:drawable="@drawable/ic_launcher_background" />
    <foreground android:drawable="@drawable/ic_launcher_foreground" />
</adaptive-icon>
"""
    for fname in ("ic_launcher.xml", "ic_launcher_round.xml"):
        with open(os.path.join(anydpi, fname), "w", encoding="utf-8", newline="\n") as f:
            f.write(adaptive_xml)

    bg_xml = """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <gradient
        android:angle="315"
        android:startColor="#F62841"
        android:centerColor="#E30A16"
        android:endColor="#AD061A"
        android:type="linear" />
</shape>
"""
    with open(os.path.join(drawable_dir, "ic_launcher_background.xml"), "w", encoding="utf-8", newline="\n") as f:
        f.write(bg_xml)

    # 432x432 adaptive foreground with Momo cleanly centered inside 64% Android safe zone
    fg_size = 432
    momo_fit = int(fg_size * 0.66)
    momo_scaled = momo_cutout.resize((momo_fit, momo_fit), Image.LANCZOS)
    fg = Image.new("RGBA", (fg_size, fg_size), (0, 0, 0, 0))
    # Soft ambient drop shadow behind Momo inside adaptive icon
    alpha = momo_scaled.split()[3]
    sh = Image.new("RGBA", (fg_size, fg_size), (0, 0, 0, 0))
    sh_alpha = alpha.point(lambda v: int(v * 0.25)).filter(ImageFilter.GaussianBlur(8))
    off = (fg_size - momo_fit) // 2
    sh.paste((24, 4, 8, 255), (off, off + 7), sh_alpha)
    fg.alpha_composite(sh)
    fg.alpha_composite(momo_scaled, (off, off))
    fg.save(os.path.join(drawable_xxxhdpi, "ic_launcher_foreground.png"), optimize=True)

    # 3. Smooth iOS-squircle & circular legacy mipmaps (so Google OAuth & dialogs never show a sharp square!)
    cmask = circle_mask(S, inset=28)
    round_icon = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    round_icon.paste(crimson_master, (0, 0), cmask)

    densities = [
        ("mipmap-mdpi", 48),
        ("mipmap-hdpi", 72),
        ("mipmap-xhdpi", 96),
        ("mipmap-xxhdpi", 144),
        ("mipmap-xxxhdpi", 192),
    ]
    for folder, px in densities:
        dpath = os.path.join(ANDROID_RES, folder)
        os.makedirs(dpath, exist_ok=True)
        squircle_brand.resize((px, px), Image.LANCZOS).save(os.path.join(dpath, "ic_launcher.png"), optimize=True)
        round_icon.resize((px, px), Image.LANCZOS).save(os.path.join(dpath, "ic_launcher_round.png"), optimize=True)
    print("wrote Android adaptive & smooth rounded launcher icons")


def main():
    os.makedirs(OUT, exist_ok=True)
    crimson_master = Image.open(os.path.join(BRAND_DIR, "momo-crimson-master.png")).convert("RGBA").resize((S, S), Image.LANCZOS)
    dark_master = Image.open(os.path.join(BRAND_DIR, "momo-dark-master.png")).convert("RGBA").resize((S, S), Image.LANCZOS)
    momo_cutout = Image.open(os.path.join(BRAND_DIR, "momo-cutout.png")).convert("RGBA").resize((S, S), Image.LANCZOS)

    mask, pts = ios_squircle_mask(S, inset=28, power=3.9)
    ico_sizes = [(16, 16), (20, 20), (24, 24), (32, 32), (40, 40), (48, 48), (64, 64), (128, 128), (256, 256)]

    # Dark obsidian iOS edition
    dark_icon = apply_ios_finish(dark_master, mask, pts, rim_alpha=52)
    dark_icon.resize((512, 512), Image.LANCZOS).save(os.path.join(ASSETS, "logo-dark.png"), optimize=True)
    dark_icon.resize((256, 256), Image.LANCZOS).save(os.path.join(ASSETS, "momotube-dark.ico"), sizes=ico_sizes)
    print("wrote dark edition")

    for a in ACCENTS:
        icon = make_accent_icon(a, crimson_master, momo_cutout, mask, pts)
        name = f"{a:06x}"
        icon.resize((256, 256), Image.LANCZOS).save(os.path.join(OUT, name + ".png"), optimize=True)
        icon.resize((256, 256), Image.LANCZOS).save(os.path.join(OUT, name + ".ico"), sizes=ico_sizes)
        if a == BRAND:
            icon.resize((512, 512), Image.LANCZOS).save(os.path.join(ASSETS, "logo.png"), optimize=True)
            icon.resize((256, 256), Image.LANCZOS).save(os.path.join(ASSETS, "momotube.ico"), sizes=ico_sizes)
            write_svg_wrapper(icon, os.path.join(ASSETS, "logo.svg"))
            write_android_launcher_icons(icon, crimson_master, momo_cutout)
        print("wrote", name)


if __name__ == "__main__":
    main()
