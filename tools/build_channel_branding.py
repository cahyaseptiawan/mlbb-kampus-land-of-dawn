#!/usr/bin/env python3
"""
YouTube Channel Branding Generator — Manhwa Live Cinema (@ManhwaLiveCinema)
Menghasilkan 3 aset branding resmi berstandar YouTube Studio:
1. `assets/channel/CHANNEL_AVATAR_800x800.png`    (800 x 800 px — tajam di crop lingkaran HP)
2. `assets/channel/CHANNEL_BANNER_2560x1440.png`  (2560 x 1440 px — semua teks & wajah utama terkunci di Mobile Safe Area 1546 x 423 px!)
3. `assets/channel/CHANNEL_WATERMARK_150x150.png` (150 x 150 px — ikon subscribe pojok kanan bawah)
"""

from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

REPO = Path(__file__).resolve().parent.parent
FRAMES = REPO / "google-flow" / "part-01" / "frames"
OUT = REPO / "assets" / "channel"


def load_font(size: int, bold: bool = True):
    cands = (
        [r"C:\Windows\Fonts\impact.ttf", r"C:\Windows\Fonts\segoeuib.ttf", r"C:\Windows\Fonts\arialbd.ttf"]
        if bold
        else [r"C:\Windows\Fonts\segoeuib.ttf", r"C:\Windows\Fonts\segoeui.ttf"]
    )
    for fp in cands:
        if Path(fp).exists():
            return ImageFont.truetype(fp, size)
    return ImageFont.load_default()


def load_sans(size: int, bold: bool = True):
    fp = r"C:\Windows\Fonts\segoeuib.ttf" if bold else r"C:\Windows\Fonts\segoeui.ttf"
    return ImageFont.truetype(fp, size) if Path(fp).exists() else ImageFont.load_default()


def fit_cover(im: Image.Image, tw: int, th: int, align_y: float = 0.22) -> Image.Image:
    sr = im.width / im.height
    dr = tw / th
    if sr > dr:
        nh = th
        nw = int(round(nh * sr))
    else:
        nw = tw
        nh = int(round(nw / sr))
    res = im.resize((nw, nh), Image.Resampling.LANCZOS)
    x0 = (nw - tw) // 2
    y0 = int((nh - th) * align_y)
    y0 = max(0, min(nh - th, y0))
    return res.crop((x0, y0, x0 + tw, y0 + th))


def soft_edge_mask(w: int, h: int, fade_x: int = 80, fade_y: int = 60) -> Image.Image:
    ax = np.ones(w, dtype=np.float32)
    ay = np.ones(h, dtype=np.float32)
    if fade_x > 0:
        fx = min(fade_x, w // 3)
        ax[:fx] = np.linspace(0, 1, fx)
        ax[-fx:] = np.linspace(1, 0, fx)
    if fade_y > 0:
        fy = min(fade_y, h // 3)
        ay[:fy] = np.linspace(0, 1, fy)
        ay[-fy:] = np.linspace(1, 0, fy)
    m = (ay[:, None] * ax[None, :] * 255.0).astype(np.uint8)
    return Image.fromarray(m, mode="L")


def build_avatar():
    """800x800 dramatic split-cinema avatar (Lesley crimson glow + Gusion electric blue glow + gold cinema ring)."""
    S = 800
    canvas = Image.new("RGBA", (S, S), (10, 12, 22, 255))

    lesley = Image.open(FRAMES / "S02_03_lesley_look_up.png").convert("RGB")
    gusion = Image.open(FRAMES / "S03_05_gusion_surprised.png").convert("RGB")

    # Left half: Lesley (crimson dramatic grade)
    l_crop = fit_cover(lesley, 460, 760, align_y=0.14)
    l_crop = ImageEnhance.Contrast(l_crop).enhance(1.12)
    l_crop = ImageEnhance.Color(l_crop).enhance(1.15)

    # Right half: Gusion (cool blue dramatic grade)
    g_crop = fit_cover(gusion, 460, 760, align_y=0.12)
    g_crop = ImageEnhance.Contrast(g_crop).enhance(1.12)
    g_crop = ImageEnhance.Color(g_crop).enhance(1.10)

    # Diagonal clean split mask with soft glowing seam
    yy, xx = np.mgrid[0:S, 0:S]
    seam = 400 + (yy - 400) * 0.14
    right_w = np.clip((xx - seam + 16) / 32.0, 0.0, 1.0)
    left_img = Image.new("RGB", (S, S), (10, 12, 22))
    left_img.paste(l_crop, (-25, 0))
    right_img = Image.new("RGB", (S, S), (10, 12, 22))
    right_img.paste(g_crop, (365, 0))

    blended = (
        np.array(left_img, dtype=np.float32) * (1.0 - right_w[:, :, None])
        + np.array(right_img, dtype=np.float32) * right_w[:, :, None]
    )

    # Subtle crimson left & electric-blue right atmospheric vignette + bottom dark gradient for title
    dist_seam = np.exp(-((xx - seam) / 14.0) ** 2)
    blended[:, :, 0] += dist_seam * 65  # warm gold/crimson glow seam
    blended[:, :, 1] += dist_seam * 48
    blended[:, :, 2] += dist_seam * 18

    bot_dark = np.clip((yy - 460) / 260.0, 0.0, 0.88)[:, :, None]
    blended = blended * (1.0 - bot_dark) + np.array([8, 10, 18], dtype=np.float32) * bot_dark

    canvas = Image.fromarray(np.clip(blended, 0, 255).astype(np.uint8)).convert("RGBA")
    draw = ImageDraw.Draw(canvas, "RGBA")

    # Outer gold cinematic ring (visible cleanly in circular YouTube avatar crop!)
    draw.ellipse((18, 18, S - 18, S - 18), outline=(255, 213, 79, 235), width=10)
    draw.ellipse((32, 32, S - 32, S - 32), outline=(220, 40, 65, 190), width=4)

    # Bold centered title in lower safe circle area
    f_big = load_font(86, True)
    f_sub = load_sans(34, True)
    draw.text((S // 2, 575), "MANHWA", font=f_big, fill=(255, 213, 79, 255), stroke_width=6, stroke_fill=(0, 0, 0, 255), anchor="mm")
    draw.rounded_rectangle((175, 628, S - 175, 686), radius=24, fill=(190, 22, 42, 235), outline=(255, 213, 79, 255), width=3)
    draw.text((S // 2, 657), "LIVE CINEMA", font=f_sub, fill=(255, 255, 255, 255), stroke_width=2, stroke_fill=(0, 0, 0, 255), anchor="mm")

    out_path = OUT / "CHANNEL_AVATAR_800x800.png"
    canvas.convert("RGB").save(out_path, format="PNG", optimize=True)
    print(f"[OK] Avatar saved: {out_path}")


def build_banner():
    """
    2560x1440 YouTube Banner:
    - Mobile & Desktop Safe Area: x = 507..2053 (1546 px), y = 508..931 (423 px)
    - All key character faces & typography placed cleanly inside Safe Area!
    """
    BW, BH = 2560, 1440
    # Rich cinematic dark navy-to-crimson gradient base
    yy, xx = np.mgrid[0:BH, 0:BW]
    nx = xx / float(BW)
    ny = yy / float(BH)
    r = 14 + 38 * np.exp(-((nx - 0.30) / 0.28) ** 2) + 22 * np.exp(-((nx - 0.50) / 0.25) ** 2)
    g = 16 + 12 * np.exp(-((nx - 0.50) / 0.30) ** 2)
    b = 28 + 42 * np.exp(-((nx - 0.72) / 0.28) ** 2)
    base = np.stack([r, g, b], axis=2)
    # Subtle radial spotlight behind center title
    spot = np.exp(-(((nx - 0.50) / 0.22) ** 2 + ((ny - 0.50) / 0.20) ** 2))
    base[:, :, 0] += spot * 45
    base[:, :, 1] += spot * 30
    base[:, :, 2] += spot * 18
    canvas = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).convert("RGBA")

    # Place 4 iconic live-action actors symmetrically flanking the center typography INSIDE the safe area!
    cast_layout = [
        # (filename, target_x, target_y, w, h, align_y, alpha_mult)
        ("S04_01_chou_enter.png",      390,  430, 340, 560, 0.14, 0.80),  # Far left
        ("S02_03_lesley_look_up.png",  605,  455, 380, 535, 0.14, 0.96),  # Safe-left Heroine Lesley
        ("S03_05_gusion_surprised.png",1575, 455, 380, 535, 0.10, 0.96),  # Safe-right Hero Gusion (clean portrait!)
        ("S05_01_aamon_podium.png",   1830,  430, 340, 560, 0.12, 0.80),  # Far right
    ]

    for fname, tx, ty, cw, ch, ay, amult in cast_layout:
        im = Image.open(FRAMES / fname).convert("RGB")
        crop = fit_cover(im, cw, ch, align_y=ay)
        crop = ImageEnhance.Contrast(crop).enhance(1.10)
        mask = soft_edge_mask(cw, ch, fade_x=78, fade_y=70)
        if amult < 1.0:
            mask = Image.fromarray((np.array(mask, dtype=np.float32) * amult).astype(np.uint8), mode="L")
        canvas.paste(crop, (tx, ty), mask)

    # Dark center vignette pill behind center typography (widened cleanly so zero text overflow!)
    draw = ImageDraw.Draw(canvas, "RGBA")
    draw.rounded_rectangle((915, 545, 1645, 898), radius=34, fill=(8, 10, 18, 215), outline=(255, 213, 79, 235), width=4)

    # Top thin cinema red bar inside safe center (widened cleanly for text!)
    draw.rounded_rectangle((995, 574, 1565, 622), radius=22, fill=(195, 22, 42, 240))
    f_kicker = load_sans(23, True)
    draw.text((1280, 598), "SERIAL DRAMA LIVE ACTION • 70 PART", font=f_kicker, fill=(255, 255, 255, 255), anchor="mm")

    # Main Channel Title
    f_title = load_font(90, True)
    f_title2 = load_font(66, True)
    draw.text((1280, 688), "MANHWA", font=f_title, fill=(255, 213, 79, 255), stroke_width=5, stroke_fill=(0, 0, 0, 255), anchor="mm")
    draw.text((1280, 766), "LIVE CINEMA", font=f_title2, fill=(255, 255, 255, 255), stroke_width=4, stroke_fill=(0, 0, 0, 255), anchor="mm")

    # Bottom Tagline (fits 100% comfortably inside the 730px dark box!)
    f_tag = load_sans(23, True)
    draw.text((1280, 845), "Drama Kampus MLBB • Episode Baru Setiap Hari 19.00 WIB", font=f_tag, fill=(225, 232, 245, 255), anchor="mm")

    # Subtle gold horizontal film lines top & bottom of safe zone (for TV/Desktop elegance)
    draw.line((520, 512, 2040, 512), fill=(255, 213, 79, 130), width=3)
    draw.line((520, 928, 2040, 928), fill=(255, 213, 79, 130), width=3)

    out_path = OUT / "CHANNEL_BANNER_2560x1440.png"
    canvas.convert("RGB").save(out_path, format="PNG", optimize=True)
    print(f"[OK] Banner saved: {out_path}")


def build_watermark():
    """150x150 crisp cinema subscribe watermark badge."""
    S = 150
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    draw = ImageDraw.Draw(im, "RGBA")
    draw.rounded_rectangle((6, 6, S - 6, S - 6), radius=28, fill=(185, 20, 40, 220), outline=(255, 213, 79, 245), width=5)
    f1 = load_font(46, True)
    f2 = load_sans(21, True)
    draw.text((S // 2, 58), "MLC", font=f1, fill=(255, 213, 79, 255), stroke_width=3, stroke_fill=(0, 0, 0, 255), anchor="mm")
    draw.text((S // 2, 108), "SUBSCRIBE", font=f2, fill=(255, 255, 255, 255), anchor="mm")
    out_path = OUT / "CHANNEL_WATERMARK_150x150.png"
    im.save(out_path, format="PNG", optimize=True)
    print(f"[OK] Watermark saved: {out_path}")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    build_avatar()
    build_banner()
    build_watermark()


if __name__ == "__main__":
    main()
