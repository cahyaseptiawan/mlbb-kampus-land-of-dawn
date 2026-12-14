#!/usr/bin/env python3
"""
DIRECTOR'S CUT REBUILD — PART 01 ("Hari Pertama & Rahasia Paxley")
Memperbaiki seluruh masalah kontinuitas dari rough cut pertama:

1. ALUR 100% LINEAR & NYAMBUNG (Tanpa flashback bolak-balik yang membingungkan):
   Scene 1 (Gerbang & Misi Ayah + Chat Harley)
   -> Scene 2 (Narator jembatan -> Kamera Jatuh -> Lesley Panik -> Gusion OTS -> Lesley Balas)
   -> Scene 3 (Gusion Lempar Uang -> Lesley Menolak -> Gusion Terdiam Kaget)
   -> Scene 4 (Chou Melerai & MENYEBUT NAMA "Gusion Paxley" -> Lesley Syok "Paxley?!")
   -> Scene 5 (Narator jembatan -> Aamon di Podium -> Makro Pin Pedang Perak -> Senior Bekukan Beasiswa -> Lesley Syok -> Senyum Licik Alice Cliffhanger!)
2. SUARA 100% KONSISTEN (1 Karakter = 1 Suara Tetap dari awal sampai akhir, TIDAK berubah-ubah tiap klip Veo!)
   - Waktu mulai audio dialog disinkronkan persis ke jendela buka-mulut (speech window) hasil analisis tiap klip Veo 3.1!
   - Ambient SFX asli dari Veo 3.1 tetap dipertahankan halus di belakang + BGM sinematik bebas hak cipta.
3. SUBTITEL SINKRON PER FRASA (berganti dinamis tiap 1.5–2.5 detik, bukan teks beku!)
   - [VO: NARATOR] -> Kuning Emas (#FFD54F)
   - [VO: KARAKTER] -> Putih (#FFFFFF) + Badge Nama
   - [VO: LESLEY (BATIN)] -> Biru Pucat + Efek Echo Reverb
4. POSISI BADGE BERSIH (tidak menutupi bibir/wajah Alice di cliffhanger!) + Transisi halus antar lokasi.
"""

import asyncio
import math
import subprocess
import textwrap
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.io import wavfile
import edge_tts

W, H = 1080, 1920
FPS = 30
SR = 48000

REPO_ROOT = Path(__file__).resolve().parent.parent
RENDER_DIR = REPO_ROOT / "render" / "part-01"
VEO_DIR = RENDER_DIR / "veo_clips"
DC_DIR = RENDER_DIR / "directors_cut_work"
OUT_MP4 = RENDER_DIR / "PART_01_VEO3_FINAL_SHORTS.mp4"

# 1 Karakter = 1 Suara Permanen Terkunci (Terpisah Tegas dari Narator!)
VOICES = {
    "NARATOR": {
        "voice": "en-US-BrianMultilingualNeural",
        "rate": "+10%",
        "pitch": "-4Hz",
        "af": "lowshelf=g=3:f=140,highpass=f=70,acompressor=threshold=-18dB:ratio=3,volume=1.18",
        "color": "#FFD54F",
    },
    "LESLEY": {
        "voice": "id-ID-GadisNeural",
        "rate": "+14%",
        "pitch": "+0Hz",
        "af": "highpass=f=90,acompressor=threshold=-18dB:ratio=2.5,volume=1.15",
        "color": "#F06292",
    },
    "LESLEY_BATIN": {
        "voice": "id-ID-GadisNeural",
        "rate": "+10%",
        "pitch": "-1Hz",
        "af": "highpass=f=200,lowpass=f=5800,aecho=0.8:0.75:55|110:0.28|0.16,volume=1.12",
        "color": "#F48FB1",
    },
    "GUSION": {
        "voice": "id-ID-ArdiNeural",
        "rate": "+10%",
        "pitch": "-6Hz",
        "af": "lowshelf=g=2.5:f=150,highpass=f=75,acompressor=threshold=-18dB:ratio=2.5,volume=1.18",
        "color": "#42A5F5",
    },
    "CHOU": {
        "voice": "id-ID-ArdiNeural",
        "rate": "+18%",
        "pitch": "+13Hz",
        "af": "treble=g=2.5:f=2800,highpass=f=100,acompressor=threshold=-18dB:ratio=2.5,volume=1.18",
        "color": "#FFA726",
    },
    "AAMON": {
        "voice": "id-ID-ArdiNeural",
        "rate": "+4%",
        "pitch": "-14Hz",
        "af": "lowshelf=g=3:f=130,highpass=f=180,lowpass=f=5200,aecho=0.8:0.78:65|130:0.30|0.16,volume=1.22",
        "color": "#5C6BC0",
    },
    "SENIOR_PANITIA": {
        "voice": "id-ID-ArdiNeural",
        "rate": "+15%",
        "pitch": "+7Hz",
        "af": "highpass=f=280,lowpass=f=4300,aecho=0.8:0.75:60:0.28,volume=1.20",
        "color": "#EF5350",
    },
}

# 100% LINEAR, CRYSTAL-CLEAR C-DRAMA SEQUENCE (Every single beat connects logically!)
SHOTS = [
    # === SCENE 1: OPENING — GERBANG KAMPUS & MISI LESLEY ===
    {
        "id": "01",
        "clip": "04_Girl_gazing_upward_at_campus.mp4",
        "clip_start": 0.0,
        "vo_delay": 0.25,
        "speaker": "NARATOR",
        "mood": "warm",
        "top_hook": "ANAK BEASISWA MASUK KAMPUS ELIT... DEMI BONGKAR RAHASIA AYAHNYA!",
        "badge": "LESLEY VANCE — Mahasiswi Beasiswa Penuh",
        "sfx": "whoosh",
        "veo_amb_vol": 0.22,
        "text": "Ini adalah Universitas Land of Dawn, kampus elit milik konglomerat Keluarga Paxley. Hari ini, Lesley Vance masuk lewat jalur beasiswa penuh... bukan cuma untuk kuliah.",
    },
    {
        "id": "02",
        "clip": "05_Woman_holding_smartphone.mp4",
        "clip_start": 0.0,
        "vo_delay": 0.25,
        "speaker": "LESLEY_BATIN",
        "mood": "warm",
        "top_label": "CHAT ADIKNYA (HARLEY): Semangat kuliahnya Kak!",
        "badge": None,
        "sfx": None,
        "veo_amb_vol": 0.28,
        "text": "Tenang aja, Harley... Kakak pasti jaga beasiswa ini baik-baik.",
    },
    {
        "id": "03",
        "clip": "06_Determined_woman_looking_up.mp4",
        "clip_start": 0.0,
        "vo_delay": 0.20,
        "speaker": "LESLEY_BATIN",
        "mood": "warm_mystery",
        "top_label": None,
        "badge": None,
        "sfx": None,
        "veo_amb_vol": 0.22,
        "text": "Ayah... lima tahun lalu Ayah tewas misterius saat bekerja di kampus ini. Aku janji akan cari tahu apa yang sebenarnya mereka sembunyikan!",
    },
    # === SCENE 2: INSIDEN TABRAKAN DI KORIDOR ===
    {
        "id": "04",
        "clip": "01_Camera_on_marble_floor.mp4",
        "clip_start": 0.0,
        "vo_delay": 0.35,
        "speaker": "NARATOR",
        "mood": "tension",
        "top_label": "KORIDOR GEDUNG UTAMA — 10 MENIT KEMUDIAN",
        "badge": None,
        "sfx": "crash_boom",
        "veo_amb_vol": 0.30,
        "text": "Namun baru masuk gedung utama, Lesley tak sengaja menabrak seseorang... hingga kamera peninggalan ayahnya jatuh dan kopi tumpah ke baju pria itu!",
    },
    {
        "id": "05",
        "clip": "07_Girl_apologizing_for_dropped_camera.mp4",
        "clip_start": 0.45,  # synced directly to Veo mouth opening (0.50s)
        "vo_delay": 0.08,
        "speaker": "LESLEY",
        "mood": "tension",
        "badge": None,
        "sfx": None,
        "veo_amb_vol": 0.0,  # replace inconsistent Veo voice with locked Lesley voice synced to lips!
        "text": "Aduh! Maaf, aku beneran nggak sengaja... ya ampun, kameraku!",
    },
    {
        "id": "06",
        "clip": "02_Man_speaking_in_hallway.mp4",
        "clip_start": 0.70,  # synced directly to Gusion mouth opening (0.80s)
        "vo_delay": 0.08,
        "speaker": "GUSION",
        "mood": "tension",
        "badge": "GUSION — Mahasiswa Elit (Baju Terkena Kopi)",
        "sfx": None,
        "veo_amb_vol": 0.0,
        "text": "Kalau nggak sanggup ganti rugi, lain kali jalan pakai mata!",
    },
    {
        "id": "07",
        "clip": "03_Girl_speaking_in_campus_corridor.mp4",
        "clip_start": 0.75,  # synced directly to Lesley mouth opening (0.85s)
        "vo_delay": 0.08,
        "speaker": "LESLEY",
        "mood": "tension",
        "badge": None,
        "sfx": None,
        "veo_amb_vol": 0.0,
        "text": "Aku kan udah minta maaf! Kalau punya uang banyak, tolong beli sedikit sopan santun.",
    },
    # === SCENE 3: PENGHINAAN UANG & HARGA DIRI ===
    {
        "id": "08",
        "clip": "08_Man_holding_banknotes.mp4",
        "clip_start": 0.20,
        "vo_delay": 0.15,
        "speaker": "GUSION",
        "mood": "tension",
        "badge": None,
        "sfx": "whoosh",
        "veo_amb_vol": 0.0,
        "text": "Oh... anak beasiswa. Pantesan buru-buru. Udah, ambil uang ini, beli kamera baru yang lebih layak.",
    },
    {
        "id": "09",
        "clip": "09_Girl_speaks_forcefully.mp4",
        "clip_start": 0.35,  # synced directly to Lesley speaking (0.40s)
        "vo_delay": 0.08,
        "speaker": "LESLEY",
        "mood": "tension",
        "badge": None,
        "sfx": "slap_hit",
        "veo_amb_vol": 0.0,
        "text": "Simpan uangmu! Kamera ini peninggalan ayahku... nggak semua hal di dunia ini bisa dibeli pakai uang!",
    },
    {
        "id": "10",
        "clip": "10_Actor_reacting_in_surprise.mp4",
        "clip_start": 0.50,
        "vo_delay": 0.20,
        "speaker": "NARATOR",
        "mood": "tension",
        "badge": None,
        "sfx": None,
        "veo_amb_vol": 0.18,
        "text": "Gusion langsung terdiam kaget. Belum pernah ada mahasiswa yang berani membentaknya seperti itu.",
    },
    # === SCENE 4: CHOU MELERAI & MENYEBUT NAMA "GUSION PAXLEY" ===
    {
        "id": "11",
        "clip": "11_Student_offering_paper_folder.mp4",
        "clip_start": 0.40,  # synced directly to Chou speaking (0.50s)
        "vo_delay": 0.08,
        "speaker": "CHOU",
        "mood": "light",
        "badge": "CHOU — Anak Beasiswa (Jurusan Olahraga)",
        "sfx": "whoosh",
        "veo_amb_vol": 0.0,
        "text": "Waduh santai dong Bro! Baru hari pertama udah mau duel? Gila, kamu berani banget ngelawan Gusion Paxley! Kenalin, aku Chou, sama-sama anak beasiswa!",
    },
    {
        "id": "12",
        "clip": "12_Woman_speaking_in_Indonesian.mp4",
        "clip_start": 1.45,  # synced directly to Lesley opening mouth (1.65s) — NEVER CUTS OFF!
        "vo_delay": 0.12,
        "speaker": "LESLEY",
        "mood": "mystery",
        "badge": None,
        "sfx": "boom_low",
        "veo_amb_vol": 0.0,
        "text": "Tunggu... tadi kamu bilang nama belakangnya... Paxley?!",
    },
    # === SCENE 5: TRANSISI KE AULA OSPEK & CLIFFHANGER ===
    {
        "id": "13",
        "clip": "13_Chairman_speaking_at_podium.mp4",
        "clip_start": 0.0,
        "vo_delay": 0.20,
        "speaker": "NARATOR",
        "mood": "grand_mystery",
        "top_label": "1 JAM KEMUDIAN — UPACARA OSPEK DI AULA BESAR",
        "badge": "AAMON PAXLEY — Ketua Yayasan (Kakak Gusion)",
        "sfx": "whoosh",
        "veo_amb_vol": 0.10,
        "force_dur": 4.4,
        "text": "Satu jam kemudian di Aula Ospek, kakak Gusion—Aamon Paxley sang Ketua Yayasan—naik ke podium.",
    },
    {
        "id": "14",
        "clip": "13_Chairman_speaking_at_podium.mp4",
        "clip_start": 2.2,
        "vo_delay": 0.08,
        "speaker": "AAMON",
        "mood": "grand_mystery",
        "top_label": "AULA BESAR UNIVERSITAS LAND OF DAWN",
        "badge": None,
        "sfx": None,
        "veo_amb_vol": 0.0,
        "text": "Selamat datang di Universitas Land of Dawn. Yayasan Paxley hanya menerima mahasiswa terbaik.",
    },
    {
        "id": "15",
        "clip": "14_Spotlight_glints_on_sword_pin.mp4",
        "clip_start": 0.0,
        "vo_delay": 0.30,
        "speaker": "LESLEY_BATIN",
        "mood": "shock",
        "badge": None,
        "sfx": "heartbeat",
        "veo_amb_vol": 0.20,
        "text": "Pin pedang perak di jasnya itu... sama persis dengan foto terakhir Ayah sebelum kecelakaan!",
    },
    {
        "id": "16",
        "clip": "15_Committee_officer_speaking.mp4",
        "clip_start": 0.05,  # synced directly to Senior Panitia speaking
        "vo_delay": 0.08,
        "speaker": "SENIOR_PANITIA",
        "mood": "cliffhanger",
        "badge": "PENGUMUMAN DARURAT PANITIA OSPEK",
        "sfx": "boom_low",
        "veo_amb_vol": 0.0,
        "text": "Perhatian! Untuk mahasiswa baru bernama Lesley Vance, harap segera maju ke depan! Berkas beasiswamu resmi dibekukan hari ini!",
    },
    {
        "id": "17",
        "clip": "16_Eyepatch_student_freezes_in_shock.mp4",
        "clip_start": 1.0,
        "vo_delay": 0.15,
        "speaker": "NARATOR",
        "mood": "cliffhanger",
        "badge": None,
        "sfx": None,
        "veo_amb_vol": 0.40,  # keep real shocked auditorium student murmurs!
        "text": "Seisi aula langsung gempar! Lesley membeku tak percaya!",
    },
    {
        "id": "18",
        "clip": "17_Actress_smirking_in_auditorium.mp4",
        "clip_start": 0.2,
        "vo_delay": 0.25,
        "speaker": "NARATOR",
        "mood": "cliffhanger",
        "badge": "ALICE — Wakil Rektor (Tersenyum Licik)",
        "badge_low": True,  # place below chin so Alice's smirk is 100% unobstructed!
        "sfx": "cliffhanger_boom",
        "veo_amb_vol": 0.15,
        "text": "Baru hari pertama masuk kampus... siapa sebenarnya yang menjebak Lesley?!",
    },
]


def load_font(size: int, bold: bool = True):
    fp = r"C:\Windows\Fonts\segoeuib.ttf" if bold else r"C:\Windows\Fonts\segoeui.ttf"
    return ImageFont.truetype(fp, size) if Path(fp).exists() else ImageFont.load_default()


def hex_to_rgb(hex_str: str) -> tuple:
    h = hex_str.lstrip("#")
    return tuple(int(h[i : i + 2], 16) for i in (0, 2, 4))


def probe_duration(path: Path) -> float:
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", str(path)],
        text=True,
    ).strip()
    return float(out)


async def gen_vo(text: str, cfg: dict, out_wav: Path):
    if out_wav.exists() and out_wav.stat().st_size > 8000:
        return
    tmp_mp3 = out_wav.with_suffix(".mp3")
    last_err = None
    for attempt in range(5):
        try:
            comm = edge_tts.Communicate(text=text, voice=cfg["voice"], rate=cfg["rate"], pitch=cfg["pitch"])
            await comm.save(str(tmp_mp3))
            if tmp_mp3.exists() and tmp_mp3.stat().st_size > 1000:
                break
        except Exception as exc:
            last_err = exc
            await asyncio.sleep(1.5 * (attempt + 1))
    else:
        raise RuntimeError(f"TTS failed after 5 retries: {last_err}")
    subprocess.run([
        "ffmpeg", "-y", "-i", str(tmp_mp3),
        "-af", f"{cfg['af']},aresample={SR}",
        "-ac", "2", "-ar", str(SR),
        str(out_wav),
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def synth_sfx(kind: str) -> np.ndarray:
    if kind == "crash_boom":
        dur = 0.85
        t = np.linspace(0, dur, int(SR * dur), endpoint=False)
        freq = 115 * np.exp(-t * 5.0) + 32
        sub = np.sin(2 * np.pi * np.cumsum(freq) / SR) * np.exp(-t * 4.5)
        noise = np.random.randn(len(t)) * np.exp(-t * 16.0) * 0.45
        sig = (sub * 0.85 + noise) * 0.72
        return np.stack([sig, sig], axis=1)
    if kind == "slap_hit":
        dur = 0.45
        t = np.linspace(0, dur, int(SR * dur), endpoint=False)
        snap = np.random.randn(len(t)) * np.exp(-t * 28.0) * 0.65
        thump = np.sin(2 * np.pi * 95 * t) * np.exp(-t * 12.0) * 0.65
        sig = (snap + thump) * 0.68
        return np.stack([sig, sig], axis=1)
    if kind == "whoosh":
        dur = 0.38
        t = np.linspace(0, dur, int(SR * dur), endpoint=False)
        env = np.sin(np.pi * t / dur) ** 2
        noise = np.random.randn(len(t))
        smooth = np.convolve(noise, np.ones(18) / 18.0, mode="same")
        sig = smooth * env * 0.30
        return np.stack([sig, sig], axis=1)
    if kind == "boom_low":
        dur = 1.1
        t = np.linspace(0, dur, int(SR * dur), endpoint=False)
        freq = 85 * np.exp(-t * 3.0) + 28
        sig = np.sin(2 * np.pi * np.cumsum(freq) / SR) * np.exp(-t * 2.8) * 0.72
        return np.stack([sig, sig], axis=1)
    if kind == "heartbeat":
        dur = 1.6
        t = np.linspace(0, dur, int(SR * dur), endpoint=False)
        sig = np.zeros_like(t)
        for off, amp in [(0.05, 0.85), (0.30, 0.55), (0.85, 0.85), (1.10, 0.55)]:
            m = t >= off
            dt = t[m] - off
            sig[m] += np.sin(2 * np.pi * (55 * np.exp(-dt * 8) + 28) * dt) * np.exp(-dt * 14) * amp
        sig += np.sin(2 * np.pi * 2400 * t) * np.exp(-t * 1.4) * 0.035
        return np.stack([sig, sig], axis=1)
    if kind == "cliffhanger_boom":
        dur = 2.2
        t = np.linspace(0, dur, int(SR * dur), endpoint=False)
        freq = 92 * np.exp(-t * 1.8) + 26
        sub = np.sin(2 * np.pi * np.cumsum(freq) / SR) * np.exp(-t * 1.3) * 0.85
        brass = (np.sin(2 * np.pi * 110 * t) + 0.5 * np.sin(2 * np.pi * 165 * t)) * np.exp(-t * 1.5) * 0.22
        sig = np.tanh((sub + brass) * 1.15) * 0.75
        return np.stack([sig, sig], axis=1)
    return np.zeros((1, 2))


def synth_bgm(total_dur: float, timeline: list) -> np.ndarray:
    n = int(math.ceil(total_dur * SR))
    t = np.linspace(0, total_dur, n, endpoint=False)
    bgm = np.zeros((n, 2), dtype=np.float64)
    chords = {
        "warm": ([261.63, 329.63, 392.00, 493.88], 0.11, 0.5),
        "warm_mystery": ([220.00, 261.63, 329.63], 0.11, 0.7),
        "tension": ([146.83, 174.61, 207.65], 0.13, 2.3),
        "light": ([293.66, 369.99, 440.00], 0.10, 1.5),
        "mystery": ([130.81, 155.56, 196.00], 0.13, 1.0),
        "grand_mystery": ([110.00, 164.81, 220.00, 261.63], 0.13, 0.8),
        "shock": ([110.00, 155.56, 233.08], 0.14, 2.6),
        "cliffhanger": ([98.00, 146.83, 196.00, 233.08], 0.16, 2.8),
    }
    for seg in timeline:
        s0 = int(seg["start"] * SR)
        s1 = min(n, int(seg["end"] * SR))
        if s1 <= s0:
            continue
        st = t[s0:s1]
        notes, gain, pulse = chords.get(seg["mood"], chords["tension"])
        pad = np.zeros_like(st)
        for idx, f in enumerate(notes):
            pad += np.sin(2 * np.pi * f * (1.0 + (idx - 1) * 0.002) * st) * (0.45 / len(notes))
            pad += np.sin(2 * np.pi * (f * 2.0) * st) * (0.10 / len(notes))
        lfo = 0.78 + 0.22 * np.sin(2 * np.pi * pulse * st)
        fade = min(int(0.25 * SR), (s1 - s0) // 3)
        env = np.ones_like(st)
        if fade > 1:
            env[:fade] = np.linspace(0, 1, fade)
            env[-fade:] = np.linspace(1, 0, fade)
        w = pad * lfo * env * gain
        bgm[s0:s1, 0] += w
        bgm[s0:s1, 1] += w * 0.96
    return bgm


def split_chunks(text: str, t_start: float, t_end: float) -> list:
    words = text.split()
    chunks, cur = [], []
    for w in words:
        cur.append(w)
        if len(" ".join(cur)) >= 34 or (w.endswith((".", "!", "?", "...")) and len(cur) >= 3):
            chunks.append(" ".join(cur))
            cur = []
    if cur:
        chunks.append(" ".join(cur))
    tot = sum(max(1, len(c)) for c in chunks)
    dur = max(0.25, t_end - t_start)
    out, t0 = [], t_start
    for c in chunks:
        cd = dur * (max(1, len(c)) / tot)
        out.append((t0, t0 + cd, c))
        t0 += cd
    return out


def make_chunk_overlay(shot: dict, chunk_text: str, show_badge: bool, out_png: Path):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(im, "RGBA")
    SAFE_X1, SAFE_X2 = 65, 875
    SAFE_CX = (SAFE_X1 + SAFE_X2) // 2

    f_hook = load_font(36, True)
    f_lbl = load_font(22, True)
    f_badge = load_font(26, True)
    f_sp = load_font(25, True)
    f_sub = load_font(42, True)

    if shot.get("top_hook"):
        lines = textwrap.wrap(shot["top_hook"], width=29)
        bh = 42 * len(lines) + 24
        draw.rounded_rectangle((SAFE_X1, 298, SAFE_X2, 298 + bh), radius=16, fill=(185, 20, 35, 230), outline=(255, 213, 79, 255), width=3)
        for i, ln in enumerate(lines):
            draw.text((SAFE_CX, 298 + 32 + i * 42), ln, font=f_hook, fill=(255, 255, 255, 255), stroke_width=3, stroke_fill=(0, 0, 0, 255), anchor="mm")
    elif shot.get("top_label"):
        draw.rounded_rectangle((SAFE_X1, 302, SAFE_X2, 354), radius=12, fill=(15, 20, 35, 215), outline=(255, 213, 79, 225), width=2)
        draw.text((SAFE_CX, 328), shot["top_label"], font=f_lbl, fill=(255, 213, 79, 255), stroke_width=2, stroke_fill=(0, 0, 0, 255), anchor="mm")

    # Lower badge slightly on tight close-up Alice so her smirk is 100% visible!
    is_low = shot.get("badge_low", False)
    badge_y = 1042 if is_low else 975
    pill_y = 1106 if is_low else 1048
    sub_y = 1178 if is_low else 1126

    if show_badge and shot.get("badge"):
        rgb = hex_to_rgb(VOICES[shot["speaker"]]["color"])
        draw.rounded_rectangle((SAFE_X1, badge_y, SAFE_X2, badge_y + 52), radius=12, fill=(12, 16, 28, 225), outline=(*rgb, 255), width=3)
        draw.rounded_rectangle((SAFE_X1, badge_y, SAFE_X1 + 14, badge_y + 52), radius=6, fill=(*rgb, 255))
        draw.text((SAFE_X1 + 26, badge_y + 26), shot["badge"], font=f_badge, fill=(255, 255, 255, 255), anchor="lm")

    if chunk_text:
        sp = shot["speaker"]
        is_nar = sp == "NARATOR"
        is_bat = sp == "LESLEY_BATIN"
        rgb = hex_to_rgb(VOICES[sp]["color"])
        sp_lbl = "NARATOR" if is_nar else ("LESLEY (DALAM HATI)" if is_bat else sp.replace("_", " "))
        pw = max(165, len(sp_lbl) * 16 + 32)
        draw.rounded_rectangle((SAFE_CX - pw // 2, pill_y, SAFE_CX + pw // 2, pill_y + 38), radius=18, fill=(*rgb, 240))
        draw.text((SAFE_CX, pill_y + 19), sp_lbl, font=f_sp, fill=(15, 15, 20, 255) if is_nar else (255, 255, 255, 255), anchor="mm")

        sub_col = (255, 213, 79, 255) if is_nar else ((220, 238, 255, 255) if is_bat else (255, 255, 255, 255))
        lines = textwrap.wrap(chunk_text, width=26)[:2]
        for i, ln in enumerate(lines):
            draw.text((SAFE_CX, sub_y + i * 48), ln, font=f_sub, fill=sub_col, stroke_width=5, stroke_fill=(0, 0, 0, 255), anchor="mm")

    im.save(out_png, format="PNG")


def make_endcard_mp4(out_mp4: Path):
    im = Image.new("RGB", (W, H), (8, 10, 16))
    draw = ImageDraw.Draw(im)
    SAFE_CX = (65 + 875) // 2
    f_big = load_font(62, True)
    f_sub = load_font(34, True)
    draw.text((SAFE_CX, 820), "BERSAMBUNG", font=f_big, fill=(255, 213, 79), anchor="mm")
    draw.text((SAFE_CX, 900), "KE PART 2...", font=f_big, fill=(255, 255, 255), anchor="mm")
    draw.text((SAFE_CX, 995), "Siapa yang membekukan beasiswa Lesley?", font=f_sub, fill=(220, 220, 220), anchor="mm")
    png = out_mp4.with_suffix(".png")
    im.save(png)
    subprocess.run([
        "ffmpeg", "-y", "-loop", "1", "-i", str(png),
        "-t", "1.9", "-r", str(FPS),
        "-c:v", "libx264", "-preset", "fast", "-crf", "20", "-pix_fmt", "yuv420p", "-an",
        str(out_mp4),
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


async def main():
    DC_DIR.mkdir(parents=True, exist_ok=True)
    vo_dir = DC_DIR / "vo"
    vo_dir.mkdir(exist_ok=True)
    seg_dir = DC_DIR / "segs"
    seg_dir.mkdir(exist_ok=True)

    print("1/4 Generating 100% consistent locked Indonesian VO (Linear Director's Cut)...", flush=True)
    timeline = []
    cur_t = 0.0
    for s in SHOTS:
        vo_wav = vo_dir / f"vo_{s['id']}_{s['speaker']}.wav"
        await gen_vo(s["text"], VOICES[s["speaker"]], vo_wav)
        vo_dur = probe_duration(vo_wav)
        seg_dur = s.get("force_dur") or (s["vo_delay"] + vo_dur + 0.35)
        entry = dict(s)
        entry["vo_wav"] = str(vo_wav)
        entry["vo_dur"] = vo_dur
        entry["start"] = cur_t
        entry["vo_start"] = cur_t + s["vo_delay"]
        entry["vo_end"] = cur_t + s["vo_delay"] + vo_dur
        entry["end"] = cur_t + seg_dur
        entry["dur"] = seg_dur
        timeline.append(entry)
        cur_t += seg_dur
        print(f"  [{s['id']}] {s['speaker']:14s} | {entry['start']:6.2f}s - {entry['end']:6.2f}s ({seg_dur:.2f}s) | {s['clip']}", flush=True)

    total_video_dur = cur_t + 1.9  # + endcard
    print(f"2/4 Rendering 18 video segments with phrase-synced Safe-Zone subtitles (Total: {total_video_dur:.2f}s)...", flush=True)

    concat_segs = []
    for entry in timeline:
        src_mp4 = VEO_DIR / entry["clip"]
        src_dur = probe_duration(src_mp4)
        avail = max(0.8, src_dur - entry["clip_start"])
        seg_dur = entry["dur"]

        # Keep Veo motion crisp and natural (max 1.25x slight slow-mo, smooth loop if needed)
        pts = min(1.25, max(1.0, seg_dur / avail))
        loop_args = ["-stream_loop", "1"] if seg_dur > (avail * pts) else []

        # Create phrase-synced transparent overlay PNGs for this segment
        chunks = split_chunks(entry["text"], entry["vo_delay"], entry["vo_delay"] + entry["vo_dur"])
        inputs = [*loop_args, "-ss", f"{entry['clip_start']:.2f}", "-i", str(src_mp4)]
        filter_parts = [
            f"[0:v]setpts={pts:.4f}*PTS,scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},fps={FPS},eq=contrast=1.04:saturation=1.04[v0]"
        ]
        prev = "v0"
        for ci, (c0, c1, ctxt) in enumerate(chunks):
            ov_png = seg_dir / f"ov_{entry['id']}_{ci}.png"
            make_chunk_overlay(entry, ctxt, show_badge=(ci <= 1), out_png=ov_png)
            inputs.extend(["-i", str(ov_png)])
            in_idx = ci + 1
            nxt = f"v{in_idx}"
            # Keep last chunk visible through end of clip cleanly
            end_expr = f"{seg_dur:.2f}" if ci == len(chunks) - 1 else f"{c1:.2f}"
            filter_parts.append(f"[{prev}][{in_idx}:v]overlay=0:0:enable='between(t,{c0:.2f},{end_expr})'[{nxt}]")
            prev = nxt

        seg_mp4 = seg_dir / f"seg_{entry['id']}.mp4"
        subprocess.run([
            "ffmpeg", "-y", *inputs,
            "-filter_complex", ";".join(filter_parts),
            "-map", f"[{prev}]", "-t", f"{seg_dur:.2f}",
            "-c:v", "libx264", "-preset", "fast", "-crf", "20", "-pix_fmt", "yuv420p", "-an",
            str(seg_mp4),
        ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        concat_segs.append(seg_mp4)
        print(f"  [VIDEO {entry['id']}] rendered ({len(chunks)} subtitle chunks)", flush=True)

    endcard = seg_dir / "seg_endcard.mp4"
    make_endcard_mp4(endcard)
    concat_segs.append(endcard)

    # Concat all video segments cleanly
    cat_txt = seg_dir / "concat.txt"
    cat_txt.write_text("\n".join(f"file '{p.as_posix()}'" for p in concat_segs), encoding="utf-8")
    video_only = DC_DIR / "video_only.mp4"
    subprocess.run([
        "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(cat_txt),
        "-c", "copy", str(video_only),
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    print("3/4 Mixing Master Audio (Locked VO + Subtle Veo Ambient + Royalty-Free BGM & SFX)...", flush=True)
    n_samples = int(math.ceil(total_video_dur * SR))
    master = synth_bgm(total_video_dur, timeline)

    for entry in timeline:
        # Optional subtle ambient from Veo 3.1 on silent/crowd clips
        if entry["veo_amb_vol"] > 0:
            amb_wav = seg_dir / f"amb_{entry['id']}.wav"
            subprocess.run([
                "ffmpeg", "-y", "-ss", f"{entry['clip_start']:.2f}", "-t", f"{entry['dur']:.2f}",
                "-i", str(VEO_DIR / entry["clip"]),
                "-ac", "2", "-ar", str(SR), str(amb_wav),
            ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            _, amb = wavfile.read(str(amb_wav))
            amb_f = amb.astype(np.float64) / 32768.0
            a0 = int(entry["start"] * SR)
            a1 = min(n_samples, a0 + len(amb_f))
            master[a0:a1] += amb_f[: a1 - a0] * entry["veo_amb_vol"]

        # SFX hit at cut point
        if entry.get("sfx"):
            sfx = synth_sfx(entry["sfx"])
            s0 = int(entry["start"] * SR)
            s1 = min(n_samples, s0 + len(sfx))
            master[s0:s1] += sfx[: s1 - s0]

        # Crisp locked VO aligned directly to speech window
        _, vo_raw = wavfile.read(entry["vo_wav"])
        vo_f = vo_raw.astype(np.float64) / 32768.0
        v0 = int(entry["vo_start"] * SR)
        v1 = min(n_samples, v0 + len(vo_f))
        master[v0:v1] *= 0.62  # auto-duck BGM cleanly during speech
        master[v0:v1] += vo_f[: v1 - v0] * 0.96

    peak = np.max(np.abs(master))
    if peak > 0.94:
        master = np.tanh(master / peak * 1.15) * 0.92
    master_wav = DC_DIR / "master_audio.wav"
    wavfile.write(str(master_wav), SR, (master * 32767.0).astype(np.int16))

    print("4/4 Muxing Final Director's Cut MP4 (GitHub-friendly <48MB, 1080x1920)...", flush=True)
    subprocess.run([
        "ffmpeg", "-y", "-i", str(video_only), "-i", str(master_wav),
        "-c:v", "libx264", "-preset", "medium", "-crf", "22", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart",
        str(OUT_MP4),
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    dur_final = probe_duration(OUT_MP4)
    sz_mb = OUT_MP4.stat().st_size / (1024 * 1024)
    print(f"[OK] DIRECTOR'S CUT PART 1 SELESAI! -> {OUT_MP4} ({dur_final:.2f}s = {int(dur_final//60)}:{int(dur_final%60):02d}, {sz_mb:.2f} MB)", flush=True)


if __name__ == "__main__":
    asyncio.run(main())
