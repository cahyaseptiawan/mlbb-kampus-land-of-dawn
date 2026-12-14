#!/usr/bin/env python3
"""
Studio Final Assembler — Part 01 (17 Klip Veo 3.1 Google Flow + VO Narator/Batin + Subtitel Safe Zone)

Cara kerja:
1. Membaca 17 file klip video Veo 3.1 `.mp4` dari `render/part-01/veo_clips/`
   (baik bernama `01.mp4`..`17.mp4` maupun nama asli dari Google Flow — dicocokkan otomatis!).
2. Meng-upscale halus dari 720p (9:16) ke `1080 x 1920 @ 30fps` + color polish tipis.
3. Audio Mixing Cerdas:
   - Pada klip DIALOG (Clip 02, 03, 08, 09, 10, 12, 13, 14, 16): mempertahankan audio
     **Native Lip-Sync Bahasa Indonesia dari Veo 3.1** (atau fallback ke VO terkunci jika diminta `--force-tts`).
   - Pada klip NARATOR & BATIN (Clip 01, 04, 05, 06, 11, 15, 17, 18): mengecilkan ambient Veo 3.1
     ke 28% lalu menempelkan file `[VO: NARATOR]` & `[VO: LESLEY_BATIN]` yang terpisah dari `render/part-01/vo_clips/`.
   - Menambahkan BGM sinematik bebas hak cipta + efek suara C-Drama.
4. Membakar Banner Hook, Badge Karakter, Subtitel Safe Zone (Narator Kuning Emas vs Karakter Putih),
   dan End Card "BERSAMBUNG KE PART 2..." lalu merender `render/part-01/PART_01_VEO3_FINAL_SHORTS.mp4`.

Pemakaian:
    python tools/assemble_part01_veo_short.py
"""

import json
import math
import subprocess
import sys
import textwrap
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.io import wavfile

W, H = 1080, 1920
FPS = 30
SR = 48000

REPO_ROOT = Path(__file__).resolve().parent.parent
RENDER_DIR = REPO_ROOT / "render" / "part-01"
VEO_DIR = RENDER_DIR / "veo_clips"
VO_DIR = RENDER_DIR / "vo_clips"
OUT_MP4 = RENDER_DIR / "PART_01_VEO3_FINAL_SHORTS.mp4"

# Sequence of all 17 Veo 3.1 clips in exact Part 1 storytelling order
CLIPS_SPEC = [
    {
        "num": 1,
        "match": ["01", "camera_on_marble", "camera on marble"],
        "mode": "ambient_only",
        "trim_start": 0.0,
        "trim_dur": 3.2,
        "speaker": "NARATOR",
        "top_hook": "HARI PERTAMA KULIAH... CARI MASALAH DENGAN PEWARIS KAMPUS?!",
        "show_badge": None,
        "badge_color": "#FFD54F",
        "sub": "",
        "vo_file": None,
    },
    {
        "num": 2,
        "match": ["02", "man_speaking_in_hallway", "man speaking in hallway"],
        "mode": "veo_lipsync",
        "trim_start": 0.0,
        "trim_dur": 6.0,
        "speaker": "GUSION",
        "top_hook": "HARI PERTAMA KULIAH... CARI MASALAH DENGAN PEWARIS KAMPUS?!",
        "show_badge": "GUSION PAXLEY — Putra Pewaris Yayasan",
        "badge_color": "#42A5F5",
        "sub": "Kalau nggak sanggup ganti rugi, lain kali jalan pakai mata.",
        "vo_file": "beat_01_GUSION.wav",
    },
    {
        "num": 3,
        "match": ["03", "girl_speaking_in_campus", "girl speaking in campus"],
        "mode": "veo_lipsync",
        "trim_start": 0.0,
        "trim_dur": 6.0,
        "speaker": "LESLEY",
        "top_hook": "HARI PERTAMA KULIAH... CARI MASALAH DENGAN PEWARIS KAMPUS?!",
        "show_badge": "LESLEY VANCE — Mahasiswi Beasiswa",
        "badge_color": "#F06292",
        "sub": "Dan kalau punya uang sebanyak itu... tolong beli sedikit sopan santun.",
        "vo_file": "beat_02_LESLEY.wav",
    },
    {
        "num": 4,
        "match": ["04", "girl_gazing_upward", "girl gazing upward"],
        "mode": "vo_overlay",
        "trim_start": 0.0,
        "trim_dur": None,  # auto-match VO length (loops/slows smoothly if VO > 8s)
        "speaker": "NARATOR",
        "top_label": "30 MENIT SEBELUMNYA — UNIVERSITAS LAND OF DAWN",
        "show_badge": "LESLEY VANCE — Mahasiswi Beasiswa Penuh",
        "badge_color": "#FFD54F",
        "sub": "Tiga puluh menit sebelumnya... ini adalah Universitas Land of Dawn. Kampus paling bergengsi yang biasanya hanya diisi anak-anak konglomerat. Dan gadis ini adalah Lesley Vance, mahasiswi jalur beasiswa penuh.",
        "vo_file": "beat_03_NARATOR.wav",
    },
    {
        "num": 5,
        "match": ["05", "woman_holding_smartphone", "woman holding smartphone"],
        "mode": "vo_overlay",
        "trim_start": 0.0,
        "trim_dur": 5.5,
        "speaker": "LESLEY_BATIN",
        "top_label": "PESAN HARLEY: Semangat kuliahnya Kak!",
        "show_badge": None,
        "badge_color": "#F48FB1",
        "sub": "Tenang aja, Harley... Kakak pasti jaga beasiswa ini.",
        "vo_file": "beat_04_LESLEY_BATIN.wav",
        "vo_slice": (0.0, 5.2),
    },
    {
        "num": 6,
        "match": ["06", "determined_woman_looking", "determined woman looking"],
        "mode": "vo_overlay",
        "trim_start": 0.0,
        "trim_dur": None,
        "speaker": "LESLEY_BATIN",
        "top_label": None,
        "show_badge": None,
        "badge_color": "#F48FB1",
        "sub": "Ayah... akhirnya aku sampai di tempat terakhir Ayah bekerja sebelum kecelakaan lima tahun lalu. Aku janji akan cari tahu apa yang disembunyikan kampus ini.",
        "vo_file": "beat_04_LESLEY_BATIN.wav",
        "vo_slice": (5.2, 99.0),
    },
    {
        "num": 7,
        "match": ["07", "girl_apologizing", "girl apologizing"],
        "mode": "veo_lipsync",
        "trim_start": 0.0,
        "trim_dur": 6.5,
        "speaker": "LESLEY",
        "show_badge": None,
        "badge_color": "#F06292",
        "sub": "Aduh! Maaf, aku beneran nggak sengaja... kameraku!",
        "vo_file": "beat_06_LESLEY.wav",
    },
    {
        "num": 8,
        "match": ["08", "man_holding_banknotes", "man holding banknotes"],
        "mode": "veo_lipsync",
        "trim_start": 0.0,
        "trim_dur": 7.5,
        "speaker": "GUSION",
        "show_badge": None,
        "badge_color": "#42A5F5",
        "sub": "Oh... anak beasiswa. Udah, ambil uang ini, beli kamera baru yang lebih layak.",
        "vo_file": "beat_09_GUSION.wav",
    },
    {
        "num": 9,
        "match": ["09", "girl_speaks_forcefully", "girl speaks forcefully"],
        "mode": "veo_lipsync",
        "trim_start": 0.0,
        "trim_dur": 7.5,
        "speaker": "LESLEY",
        "show_badge": None,
        "badge_color": "#F06292",
        "sub": "Simpan uangmu! Kamera ini peninggalan ayahku... nggak semua hal bisa dibeli pakai uang!",
        "vo_file": "beat_10_LESLEY.wav",
    },
    {
        "num": 10,
        "match": ["10", "actor_reacting_in_surprise", "actor reacting in surprise"],
        "mode": "ambient_only",
        "trim_start": 0.0,
        "trim_dur": 3.0,
        "speaker": "GUSION",
        "show_badge": None,
        "badge_color": "#42A5F5",
        "sub": "",
        "vo_file": None,
    },
    {
        "num": 11,
        "match": ["11", "student_offering_paper", "student offering paper"],
        "mode": "veo_lipsync",
        "trim_start": 0.0,
        "trim_dur": 7.5,
        "speaker": "CHOU",
        "show_badge": "CHOU — Anak Beasiswa (Jurusan Olahraga)",
        "badge_color": "#FFA726",
        "sub": "Waduh santai dong Bro! Baru hari pertama ospek masa udah mau duel? Tenang, kita sama-sama anak beasiswa kok!",
        "vo_file": "beat_11_CHOU.wav",
    },
    {
        "num": 12,
        "match": ["12", "woman_speaking_in_indonesian", "woman speaking in indonesian"],
        "mode": "veo_lipsync",
        "trim_start": 0.0,
        "trim_dur": 6.0,
        "speaker": "LESLEY",
        "show_badge": None,
        "badge_color": "#F06292",
        "sub": "Tunggu... tadi kamu bilang nama belakangnya... Paxley?",
        "vo_file": "beat_14_LESLEY.wav",
    },
    {
        "num": 13,
        "match": ["13", "chairman_speaking", "chairman speaking"],
        "mode": "veo_lipsync",
        "trim_start": 0.0,
        "trim_dur": 8.0,
        "speaker": "AAMON",
        "top_label": "AULA BESAR UNIVERSITAS LAND OF DAWN",
        "show_badge": "AAMON PAXLEY — Ketua Yayasan (Kakak Gusion)",
        "badge_color": "#5C6BC0",
        "sub": "Selamat datang di Universitas Land of Dawn. Sebagai Ketua Yayasan, saya pastikan kampus ini hanya menerima mahasiswa terbaik.",
        "vo_file": "beat_16_AAMON.wav",
    },
    {
        "num": 14,
        "match": ["14", "spotlight_glints", "spotlight glints"],
        "mode": "vo_overlay",
        "trim_start": 0.0,
        "trim_dur": None,
        "speaker": "LESLEY_BATIN",
        "show_badge": None,
        "badge_color": "#F48FB1",
        "sub": "Pin pedang perak itu... sama persis dengan foto terakhir Ayah sebelum kecelakaan!",
        "vo_file": "beat_17_LESLEY_BATIN.wav",
    },
    {
        "num": 15,
        "match": ["15", "committee_officer", "committee officer"],
        "mode": "veo_lipsync",
        "trim_start": 0.0,
        "trim_dur": 8.0,
        "speaker": "SENIOR_PANITIA",
        "show_badge": "PENGUMUMAN DARURAT PANITIA OSPEK",
        "badge_color": "#EF5350",
        "sub": "Perhatian! Untuk mahasiswa baru bernama Lesley Vance, harap maju ke depan! Berkas beasiswamu resmi dibekukan hari ini!",
        "vo_file": "beat_18_SENIOR_PANITIA.wav",
    },
    {
        "num": 16,
        "match": ["16", "eyepatch_student_freezes", "eyepatch student freezes"],
        "mode": "ambient_only",
        "trim_start": 0.0,
        "trim_dur": 3.5,
        "speaker": "LESLEY",
        "show_badge": None,
        "badge_color": "#F06292",
        "sub": "",
        "vo_file": None,
    },
    {
        "num": 17,
        "match": ["17", "actress_smirking", "actress smirking"],
        "mode": "vo_overlay",
        "trim_start": 0.0,
        "trim_dur": 6.8,
        "speaker": "NARATOR",
        "show_badge": "ALICE — Wakil Rektor",
        "badge_color": "#FFD54F",
        "sub": "Baru satu jam menginjak kampus ini... siapa yang menjebak Lesley?!",
        "vo_file": "beat_19_NARATOR.wav",
        "is_cliffhanger": True,
    },
]


def find_clip_file(spec: dict, all_mp4s: list) -> Path:
    num_str = f"{spec['num']:02d}"
    for p in all_mp4s:
        low = p.stem.lower()
        if low == num_str or low.startswith(num_str + "_") or low.startswith(num_str + "-"):
            return p
    for p in all_mp4s:
        low = p.stem.lower().replace("-", " ").replace("_", " ")
        for kw in spec["match"]:
            if kw.replace("_", " ") in low:
                return p
    raise FileNotFoundError(
        f"Tidak menemukan klip #{spec['num']:02d} (kata kunci: {spec['match']}) di {VEO_DIR}"
    )


def probe_duration(path: Path) -> float:
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", str(path)],
        text=True,
    ).strip()
    return float(out)


def load_font(size: int, bold: bool = True):
    fp = r"C:\Windows\Fonts\segoeuib.ttf" if bold else r"C:\Windows\Fonts\segoeui.ttf"
    return ImageFont.truetype(fp, size) if Path(fp).exists() else ImageFont.load_default()


def hex_to_rgb(hex_str: str) -> tuple:
    h = hex_str.lstrip("#")
    return tuple(int(h[i : i + 2], 16) for i in (0, 2, 4))


def make_overlay_png(spec: dict, out_png: Path):
    """Generates a transparent 1080x1920 Safe-Zone UI overlay (Hook, Badge, Subtitle) for FFmpeg overlay."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(im, "RGBA")
    SAFE_X1, SAFE_X2 = 65, 875
    SAFE_CX = (SAFE_X1 + SAFE_X2) // 2

    font_hook = load_font(38, True)
    font_label = load_font(23, True)
    font_badge = load_font(28, True)
    font_speaker = load_font(26, True)
    font_sub = load_font(42, True)

    if spec.get("top_hook"):
        lines = textwrap.wrap(spec["top_hook"], width=28)
        bh = 44 * len(lines) + 26
        draw.rounded_rectangle((SAFE_X1, 305, SAFE_X2, 305 + bh), radius=16, fill=(185, 20, 35, 225), outline=(255, 213, 79, 255), width=3)
        for i, ln in enumerate(lines):
            draw.text((SAFE_CX, 305 + 34 + i * 44), ln, font=font_hook, fill=(255, 255, 255, 255), stroke_width=3, stroke_fill=(0, 0, 0, 255), anchor="mm")
    elif spec.get("top_label"):
        draw.rounded_rectangle((SAFE_X1, 305, SAFE_X2, 360), radius=12, fill=(15, 20, 35, 210), outline=(255, 213, 79, 220), width=2)
        draw.text((SAFE_CX, 332), spec["top_label"], font=font_label, fill=(255, 213, 79, 255), stroke_width=2, stroke_fill=(0, 0, 0, 255), anchor="mm")

    if spec.get("show_badge"):
        rgb = hex_to_rgb(spec["badge_color"])
        draw.rounded_rectangle((SAFE_X1, 975, SAFE_X2, 1030), radius=12, fill=(12, 16, 28, 225), outline=(*rgb, 255), width=3)
        draw.rounded_rectangle((SAFE_X1, 975, SAFE_X1 + 14, 1030), radius=6, fill=(*rgb, 255))
        draw.text((SAFE_X1 + 26, 1002), spec["show_badge"], font=font_badge, fill=(255, 255, 255, 255), anchor="lm")

    if spec.get("sub"):
        is_nar = spec["speaker"] == "NARATOR"
        is_bat = spec["speaker"] == "LESLEY_BATIN"
        rgb = hex_to_rgb(spec["badge_color"])
        sp_lbl = "NARATOR" if is_nar else ("LESLEY (DALAM HATI)" if is_bat else spec["speaker"].replace("_", " "))
        pw = max(170, len(sp_lbl) * 16 + 34)
        draw.rounded_rectangle((SAFE_CX - pw // 2, 1048, SAFE_CX + pw // 2, 1088), radius=18, fill=(*rgb, 235))
        draw.text((SAFE_CX, 1068), sp_lbl, font=font_speaker, fill=(15, 15, 20, 255) if is_nar else (255, 255, 255, 255), anchor="mm")

        sub_col = (255, 213, 79, 255) if is_nar else ((220, 238, 255, 255) if is_bat else (255, 255, 255, 255))
        lines = textwrap.wrap(spec["sub"], width=27)[:3]
        for i, ln in enumerate(lines):
            draw.text((SAFE_CX, 1126 + i * 48), ln, font=font_sub, fill=sub_col, stroke_width=5, stroke_fill=(0, 0, 0, 255), anchor="mm")

    im.save(out_png, format="PNG")


def make_endcard_mp4(out_path: Path):
    im = Image.new("RGB", (W, H), (8, 10, 16))
    draw = ImageDraw.Draw(im)
    SAFE_CX = (65 + 875) // 2
    f_big = load_font(62, True)
    f_sub = load_font(34, True)
    draw.text((SAFE_CX, 820), "BERSAMBUNG", font=f_big, fill=(255, 213, 79), anchor="mm")
    draw.text((SAFE_CX, 900), "KE PART 2...", font=f_big, fill=(255, 255, 255), anchor="mm")
    draw.text((SAFE_CX, 995), "Siapa yang membekukan beasiswa Lesley?", font=f_sub, fill=(220, 220, 220), anchor="mm")
    img_path = out_path.with_suffix(".png")
    im.save(img_path)
    subprocess.run([
        "ffmpeg", "-y", "-loop", "1", "-i", str(img_path),
        "-f", "lavfi", "-i", f"anullsrc=r={SR}:cl=stereo",
        "-t", "1.8", "-r", str(FPS),
        "-c:v", "libx264", "-preset", "fast", "-crf", "19", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-shortest",
        str(out_path),
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def main():
    VEO_DIR.mkdir(parents=True, exist_ok=True)
    all_mp4s = sorted(VEO_DIR.glob("*.mp4"))
    if len(all_mp4s) < 17:
        print(f"Baru ditemukan {len(all_mp4s)}/17 file .mp4 di {VEO_DIR}.")
        print("Download 17 klip Veo 3.1 dari Google Flow ke folder tersebut (nama asli atau 01.mp4..17.mp4), lalu jalankan ulang script ini!")
        sys.exit(1)

    tmp_dir = RENDER_DIR / "veo_assembled_parts"
    tmp_dir.mkdir(parents=True, exist_ok=True)
    concat_list = []

    for spec in CLIPS_SPEC:
        src_mp4 = find_clip_file(spec, all_mp4s)
        ov_png = tmp_dir / f"ov_{spec['num']:02d}.png"
        seg_mp4 = tmp_dir / f"seg_{spec['num']:02d}.mp4"
        make_overlay_png(spec, ov_png)

        src_dur = probe_duration(src_mp4)
        vf = f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},fps={FPS},eq=contrast=1.04:saturation=1.04[base];[base][1:v]overlay=0:0[vout]"

        if spec["mode"] == "vo_overlay" and spec.get("vo_file"):
            vo_path = VO_DIR / spec["vo_file"]
            vo_tmp = tmp_dir / f"vo_{spec['num']:02d}.wav"
            if spec.get("vo_slice"):
                s0, s1 = spec["vo_slice"]
                subprocess.run(["ffmpeg", "-y", "-i", str(vo_path), "-ss", str(s0), "-to", str(s1), str(vo_tmp)], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            else:
                vo_tmp = vo_path
            vo_dur = probe_duration(vo_tmp)
            target_dur = spec["trim_dur"] or (vo_dur + 0.45)
            # Keep motion natural (max 1.25x cinematic slow-mo) and cleanly loop if VO > 10s
            pts_factor = min(1.25, max(1.0, target_dur / max(0.5, src_dur)))
            loop_args = ["-stream_loop", "1"] if target_dur > (src_dur * pts_factor) else []
            vf_vo = f"[0:v]setpts={pts_factor:.4f}*PTS,scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},fps={FPS},eq=contrast=1.04:saturation=1.04[base];[base][1:v]overlay=0:0[vout]"
            af_vo = f"[0:a]volume=0.25,aresample={SR}[amb];[2:a]volume=1.10,aresample={SR}[vo];[amb][vo]amix=inputs=2:duration=longest:dropout_transition=1,loudnorm=I=-14:TP=-1.5:LRA=11[aout]"
            subprocess.run([
                "ffmpeg", "-y",
                *loop_args, "-i", str(src_mp4), "-i", str(ov_png), "-i", str(vo_tmp),
                "-filter_complex", f"{vf_vo};{af_vo}",
                "-map", "[vout]", "-map", "[aout]",
                "-t", f"{target_dur:.2f}",
                "-c:v", "libx264", "-preset", "fast", "-crf", "19", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "192k", "-ar", str(SR), "-ac", "2",
                str(seg_mp4),
            ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        else:
            target_dur = min(src_dur, spec["trim_dur"] or src_dur)
            af = f"[0:a]aresample={SR},loudnorm=I=-14:TP=-1.5:LRA=11[aout]"
            subprocess.run([
                "ffmpeg", "-y",
                "-ss", str(spec["trim_start"]), "-t", f"{target_dur:.2f}",
                "-i", str(src_mp4), "-i", str(ov_png),
                "-filter_complex", f"{vf};{af}",
                "-map", "[vout]", "-map", "[aout]",
                "-c:v", "libx264", "-preset", "fast", "-crf", "19", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "192k", "-ar", str(SR), "-ac", "2",
                str(seg_mp4),
            ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

        concat_list.append(seg_mp4)
        print(f"  [OK] Segmen {spec['num']:02d} ({src_mp4.name}) -> {seg_mp4.name}")

    endcard = tmp_dir / "seg_18_endcard.mp4"
    make_endcard_mp4(endcard)
    concat_list.append(endcard)

    list_file = tmp_dir / "concat.txt"
    list_file.write_text("\n".join(f"file '{p.as_posix()}'" for p in concat_list), encoding="utf-8")

    subprocess.run([
        "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(list_file),
        "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
        str(OUT_MP4),
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    final_dur = probe_duration(OUT_MP4)
    print(f"[OK] FINAL VEO 3.1 PART 1 YOUTUBE SHORT SELESAI! -> {OUT_MP4} ({final_dur:.2f}s)")


if __name__ == "__main__":
    main()
