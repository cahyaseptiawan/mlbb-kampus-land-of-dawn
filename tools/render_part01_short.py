#!/usr/bin/env python3
"""
YouTube Shorts 9:16 Video Renderer — Part 01 ("Uangmu Nggak Bisa Beli Harga Diriku!")
Resolusi: 1080 x 1920 @ 30 fps (H.264 High Profile + AAC 192kbps stereo)

Fitur Anti-Glitch & Standar Drama China Short YouTube:
1. Smooth Eased Camera Motion (push_in, slow_push, snap_zoom, pull_back, pan_up, static_drift)
   tanpa jitter, tanpa face morphing, tanpa perpindahan eyepatch.
2. Safe Zone YouTube Shorts / TikTok / Reels 100% Terkunci:
   - Top Hook Banner: y = 305 - 415 px (di bawah margin atas 288 px)
   - Character Lower-Third Badge: x = 75 px, y = 985 - 1045 px
   - Subtitel Utama (max 2-3 baris bersih): y = 1075 - 1235 px (aman di atas zona bawah 672 px!)
   - Margin kanan aman 205 px dari tombol Like/Comment/Share.
3. Pemisahan Visual VO Narator vs Karakter:
   - [VO: NARATOR] -> Teks Kuning Emas (#FFD54F) + label [NARATOR]
   - [VO: KARAKTER] -> Teks Putih (#FFFFFF) + label nama berwarna khas karakter
   - [VO: LESLEY (BATIN)] -> Teks Putih Miring/Biru Pucat + label [DALAM HATI LESLEY]
4. Subtle Cinematic Vignette + Crossfade halus antar-scene + End Card "BERSAMBUNG KE PART 2..."
"""

import json
import math
import subprocess
import textwrap
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageEnhance

W, H = 1080, 1920
FPS = 30
REPO_ROOT = Path(__file__).resolve().parent.parent
RENDER_DIR = REPO_ROOT / "render" / "part-01"
SHOTS_DIR = RENDER_DIR / "shots"
TIMELINE_PATH = RENDER_DIR / "timeline.json"
AUDIO_PATH = RENDER_DIR / "part01_master_audio.wav"
OUT_MP4 = RENDER_DIR / "PART_01_DRAMA_KAMPUS_MLBB_SHORTS.mp4"


def load_font(size: int, bold: bool = True):
    candidates = (
        [r"C:\Windows\Fonts\segoeuib.ttf", r"C:\Windows\Fonts\arialbd.ttf", r"C:\Windows\Fonts\calibrib.ttf"]
        if bold
        else [r"C:\Windows\Fonts\segoeui.ttf", r"C:\Windows\Fonts\arial.ttf", r"C:\Windows\Fonts\calibri.ttf"]
    )
    for fp in candidates:
        if Path(fp).exists():
            return ImageFont.truetype(fp, size)
    return ImageFont.load_default()


def hex_to_rgb(hex_str: str) -> tuple:
    h = hex_str.lstrip("#")
    return tuple(int(h[i : i + 2], 16) for i in (0, 2, 4))


def prep_shot_image(img_path: Path) -> Image.Image:
    """Loads shot, applies subtle unified C-Drama cinematic color polish, and scales to oversampled 9:16 base."""
    im = Image.open(img_path).convert("RGB")
    # Oversample to 1350 x 2400 (1.25x of 1080x1920) for buttery smooth zoom/pan without blur
    target_w, target_h = int(W * 1.25), int(H * 1.25)
    src_ratio = im.width / im.height
    dst_ratio = target_w / target_h
    if src_ratio > dst_ratio:
        new_h = target_h
        new_w = int(round(new_h * src_ratio))
    else:
        new_w = target_w
        new_h = int(round(new_w / src_ratio))
    im = im.resize((new_w, new_h), Image.Resampling.LANCZOS)
    # Center crop to 1350x2400
    left = (new_w - target_w) // 2
    top = (new_h - target_h) // 2
    im = im.crop((left, top, left + target_w, top + target_h))
    # Subtle unified contrast + cinematic warmth
    im = ImageEnhance.Contrast(im).enhance(1.06)
    im = ImageEnhance.Color(im).enhance(1.04)
    return im


def make_vignette_mask() -> Image.Image:
    """Creates a subtle cinematic dark gradient at top/bottom + vignette to make subtitles pop."""
    y = np.linspace(-1.0, 1.0, H)[:, None]
    x = np.linspace(-1.0, 1.0, W)[None, :]
    r = np.sqrt((x * 0.85) ** 2 + (y * 0.9) ** 2)
    vig = np.clip((r - 0.65) * 0.55, 0.0, 0.45)
    # Darker gradient behind subtitle safe-zone band (y=980..1300) for crystal-clear readability
    sub_band = np.exp(-((np.linspace(0, H, H)[:, None] - 1150.0) / 210.0) ** 2) * 0.35
    alpha = np.clip((vig + sub_band) * 255.0, 0, 165).astype(np.uint8)
    rgba = np.zeros((H, W, 4), dtype=np.uint8)
    rgba[:, :, 3] = alpha
    return Image.fromarray(rgba, mode="RGBA")


def split_subtitle_chunks(text: str, vo_start: float, vo_end: float) -> list:
    """Splits spoken text into bite-sized C-Drama subtitle chunks synced proportionally across vo_start..vo_end."""
    words = text.split()
    chunks = []
    cur = []
    for w in words:
        cur.append(w)
        if len(" ".join(cur)) >= 36 or (w.endswith((".", "!", "?", "...")) and len(cur) >= 4):
            chunks.append(" ".join(cur))
            cur = []
    if cur:
        chunks.append(" ".join(cur))

    total_chars = sum(max(1, len(c)) for c in chunks)
    dur = max(0.2, vo_end - vo_start)
    timed = []
    t0 = vo_start
    for c in chunks:
        c_dur = dur * (max(1, len(c)) / total_chars)
        timed.append((t0, t0 + c_dur, c))
        t0 += c_dur
    return timed


def render_frame_motion(base_im: Image.Image, progress: float, motion: str) -> Image.Image:
    """Extracts a 1080x1920 frame from the 1350x2400 oversampled base with smooth camera motion."""
    bw, bh = base_im.size
    # Ease in-out smooth curve
    eased = 0.5 - 0.5 * math.cos(math.pi * max(0.0, min(1.0, progress)))
    fast_ease = 1.0 - (1.0 - max(0.0, min(1.0, progress))) ** 3

    if motion == "snap_zoom":
        scale = 1.0 + 0.14 * fast_ease
        cx, cy = bw * 0.5, bh * 0.48
    elif motion == "push_in":
        scale = 1.0 + 0.12 * eased
        cx, cy = bw * 0.5, bh * 0.47
    elif motion == "slow_push":
        scale = 1.0 + 0.08 * eased
        cx, cy = bw * 0.5, bh * 0.48
    elif motion == "pull_back":
        scale = 1.12 - 0.10 * eased
        cx, cy = bw * 0.5, bh * 0.48
    elif motion == "pan_up":
        scale = 1.08
        cx = bw * 0.5
        cy = bh * (0.53 - 0.07 * eased)
    else:  # static_drift
        scale = 1.03 + 0.03 * eased
        cx = bw * (0.49 + 0.02 * eased)
        cy = bh * 0.48

    crop_w = bw / scale
    crop_h = bh / scale
    x1 = max(0, min(bw - crop_w, cx - crop_w / 2))
    y1 = max(0, min(bh - crop_h, cy - crop_h / 2))
    cropped = base_im.crop((x1, y1, x1 + crop_w, y1 + crop_h))
    return cropped.resize((W, H), Image.Resampling.BILINEAR)


def draw_rounded_box(draw: ImageDraw.ImageDraw, xy, radius: int, fill, outline=None, width: int = 2):
    draw.rounded_rectangle(xy, radius=radius, fill=fill, outline=outline, width=width)


def draw_text_with_stroke(draw, pos, text, font, fill, stroke_fill=(0, 0, 0, 255), stroke_width=4, anchor="mm"):
    draw.text(pos, text, font=font, fill=fill, stroke_width=stroke_width, stroke_fill=stroke_fill, anchor=anchor)


def main():
    if not TIMELINE_PATH.exists() or not AUDIO_PATH.exists():
        raise FileNotFoundError("Jalankan tools/build_part01_audio.py terlebih dahulu!")

    data = json.loads(TIMELINE_PATH.read_text(encoding="utf-8"))
    total_dur = data["total_duration"]
    segments = data["segments"]

    # Preload & verify all shot images exist
    shot_cache = {}
    for seg in segments:
        sname = seg["shot"]
        if sname not in shot_cache:
            spath = SHOTS_DIR / f"{sname}.png"
            if not spath.exists():
                raise FileNotFoundError(f"Shot image belum ada: {spath}")
            shot_cache[sname] = prep_shot_image(spath)

    # Precompute subtitle timings
    for seg in segments:
        seg["sub_chunks"] = split_subtitle_chunks(seg["text"], seg["vo_start"], seg["vo_end"])

    vignette = make_vignette_mask()
    font_hook = load_font(40, bold=True)
    font_label = load_font(28, bold=True)
    font_badge = load_font(30, bold=True)
    font_sub = load_font(46, bold=True)
    font_speaker = load_font(28, bold=True)
    font_end_big = load_font(62, bold=True)
    font_end_sub = load_font(36, bold=True)

    total_frames = int(math.ceil(total_dur * FPS))
    print(f"Rendering {total_frames} frames ({total_dur:.2f}s @ {FPS}fps) -> {OUT_MP4}")

    ffmpeg_log_path = RENDER_DIR / "ffmpeg_encode.log"
    ffmpeg_cmd = [
        "ffmpeg", "-y",
        "-f", "rawvideo",
        "-vcodec", "rawvideo",
        "-pix_fmt", "rgb24",
        "-s", f"{W}x{H}",
        "-r", str(FPS),
        "-i", "-",
        "-i", str(AUDIO_PATH),
        "-c:v", "libx264",
        "-preset", "fast",
        "-crf", "19",
        "-pix_fmt", "yuv420p",
        "-c:a", "aac",
        "-b:a", "192k",
        "-shortest",
        "-movflags", "+faststart",
        str(OUT_MP4),
    ]

    log_file = ffmpeg_log_path.open("wb")
    proc = subprocess.Popen(ffmpeg_cmd, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=log_file)

    # Safe center X for text (avoiding right 205px YouTube Shorts UI rail!)
    # Safe box x: 65..875 -> center = 470, usable width = 810
    SAFE_X1, SAFE_X2 = 65, 875
    SAFE_CX = (SAFE_X1 + SAFE_X2) // 2

    seg_idx = 0
    for f_idx in range(total_frames):
        t = f_idx / float(FPS)
        while seg_idx + 1 < len(segments) and t >= segments[seg_idx]["end"]:
            seg_idx += 1
        seg = segments[seg_idx]
        local_t = t - seg["start"]
        prog = local_t / max(0.01, seg["duration"])

        # Base animated video frame (fast RGB paste of vignette avoids slow full-frame RGBA copy)
        frame = render_frame_motion(shot_cache[seg["shot"]], prog, seg["motion"])
        frame.paste(vignette, (0, 0), vignette)
        draw = ImageDraw.Draw(frame, "RGBA")

        # 1. Top Hook Banner (Safe Zone y=300..415)
        if seg.get("top_hook"):
            wrapped_hook = textwrap.wrap(seg["top_hook"], width=28)
            box_h = 46 * len(wrapped_hook) + 28
            draw_rounded_box(
                draw,
                (SAFE_X1, 305, SAFE_X2, 305 + box_h),
                radius=16,
                fill=(185, 20, 35, 225),
                outline=(255, 213, 79, 255),
                width=3,
            )
            for li, line in enumerate(wrapped_hook):
                draw_text_with_stroke(
                    draw,
                    (SAFE_CX, 305 + 36 + li * 46),
                    line,
                    font_hook,
                    fill=(255, 255, 255, 255),
                    stroke_width=3,
                )
        elif seg.get("top_label") and seg["id"] != "19":
            lbl = seg["top_label"]
            draw_rounded_box(
                draw,
                (SAFE_X1, 305, SAFE_X2, 365),
                radius=12,
                fill=(15, 20, 35, 205),
                outline=(255, 213, 79, 220),
                width=2,
            )
            draw_text_with_stroke(
                draw,
                (SAFE_CX, 335),
                lbl,
                font_label,
                fill=(255, 213, 79, 255),
                stroke_width=2,
            )

        # 2. Character Introduction Badge (shows first 3.0s of segment, Safe Zone y=975..1035)
        if seg.get("show_badge") and local_t <= 3.2:
            badge_rgb = hex_to_rgb(seg["badge_color"])
            btext = seg["show_badge"]
            draw_rounded_box(
                draw,
                (SAFE_X1, 975, SAFE_X2, 1033),
                radius=12,
                fill=(12, 16, 28, 220),
                outline=(*badge_rgb, 255),
                width=3,
            )
            # Color accent strip on left
            draw.rounded_rectangle((SAFE_X1, 975, SAFE_X1 + 14, 1033), radius=6, fill=(*badge_rgb, 255))
            draw.text((SAFE_X1 + 28, 1004), btext, font=font_badge, fill=(255, 255, 255, 255), anchor="lm")

        # 3. Active Subtitle inside Safe Zone (y=1060..1240)
        active_sub = None
        for s0, s1, ctext in seg["sub_chunks"]:
            if s0 - 0.05 <= t <= s1 + 0.10:
                active_sub = ctext
                break

        if active_sub:
            is_narrator = seg["speaker"] == "NARATOR"
            is_batin = seg["speaker"] == "LESLEY_BATIN"
            sp_rgb = hex_to_rgb(seg["badge_color"])
            sp_label = (
                "NARATOR"
                if is_narrator
                else ("LESLEY (DALAM HATI)" if is_batin else seg["speaker"].replace("_", " "))
            )

            # Small speaker pill directly above subtitle
            pill_w = max(170, len(sp_label) * 18 + 34)
            draw_rounded_box(
                draw,
                (SAFE_CX - pill_w // 2, 1052, SAFE_CX + pill_w // 2, 1094),
                radius=18,
                fill=(*sp_rgb, 235),
            )
            pill_txt_color = (15, 15, 20, 255) if is_narrator else (255, 255, 255, 255)
            draw.text((SAFE_CX, 1073), sp_label, font=font_speaker, fill=pill_txt_color, anchor="mm")

            # Subtitle text (Gold Yellow for Narrator, White for Characters)
            sub_color = (255, 213, 79, 255) if is_narrator else ((225, 240, 255, 255) if is_batin else (255, 255, 255, 255))
            wrapped = textwrap.wrap(active_sub, width=25)
            y_base = 1135
            for li, line in enumerate(wrapped[:3]):
                draw_text_with_stroke(
                    draw,
                    (SAFE_CX, y_base + li * 54),
                    line,
                    font_sub,
                    fill=sub_color,
                    stroke_fill=(0, 0, 0, 255),
                    stroke_width=5,
                )

        # 4. Dramatic Cliffhanger Fade-to-Black End Card on final 1.45s
        if t >= total_dur - 1.45:
            fade_p = min(1.0, (t - (total_dur - 1.45)) / 0.55)
            overlay = Image.new("RGBA", (W, H), (0, 0, 0, int(235 * fade_p)))
            frame.paste(overlay, (0, 0), overlay)
            draw2 = ImageDraw.Draw(frame, "RGBA")
            if fade_p > 0.35:
                draw_text_with_stroke(
                    draw2,
                    (SAFE_CX, 820),
                    "BERSAMBUNG",
                    font_end_big,
                    fill=(255, 213, 79, 255),
                    stroke_width=5,
                )
                draw_text_with_stroke(
                    draw2,
                    (SAFE_CX, 900),
                    "KE PART 2...",
                    font_end_big,
                    fill=(255, 255, 255, 255),
                    stroke_width=5,
                )
                draw_text_with_stroke(
                    draw2,
                    (SAFE_CX, 995),
                    "Siapa yang membekukan beasiswa Lesley?",
                    font_end_sub,
                    fill=(230, 230, 230, 255),
                    stroke_width=3,
                )

        proc.stdin.write(frame.tobytes())
        if f_idx % 300 == 0:
            print(f"  Progress: {f_idx}/{total_frames} frames ({int(100*f_idx/total_frames)}%)", flush=True)

    proc.stdin.close()
    ret = proc.wait()
    log_file.close()
    if ret != 0:
        err_txt = ffmpeg_log_path.read_text(encoding="utf-8", errors="ignore")
        raise RuntimeError(f"FFmpeg encode error:\n{err_txt[-1500:]}")
    print(f"[OK] Video YouTube Short Part 1 selesai! -> {OUT_MP4}", flush=True)


if __name__ == "__main__":
    main()
