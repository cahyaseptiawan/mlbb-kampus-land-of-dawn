#!/usr/bin/env python3
"""
DIRECTOR'S CUT ASSEMBLER — PART 02 ("Dipermalukan di Depan 1.000 Orang! Gusion Malah Bantu?!")

Fitur Standar Produksi:
1. 100% LINEAR & NYAMBUNG 1 DETIK DARI CLIFFHANGER PART 1:
   Scene 1 (Map Merah Dilempar -> Senior Panitia Tuduh Palsu -> Sorotan 1.000 Mahasiswa ke Lesley)
   -> Scene 2 (Lesley Tantang Bukti -> Alice Sandiwara & Ancam Polisi -> Chou Protes -> Alice Ancam Chou -> Aamon VIP Diam)
   -> Scene 3 (Pak Tigreal & Miya Ketua BEM Intervensi -> Ultimatum 3 Hari Alice -> Lesley Lega & Jembatan ke Koridor)
   -> Scene 4 (Lesley di Koridor Sepi -> Tangan Gusion Sodorkan Amplop -> Lesley Syok -> Pengakuan Dingin Gusion & Cliffhanger!)
2. VOICE LOCK PERMANEN (IDENTIK DENGAN PART 1 + 3 SUARA BARU TERKUNCI: ALICE, TIGREAL, MIYA):
   - Tidak pernah berubah-ubah antar klip Veo!
3. MODE `--vo-only`:
   - Bisa dijalankan SEBELUM klip Veo 3.1 selesai untuk langsung menghasilkan seluruh file VO terkunci
     (`render/part-02/directors_cut_work/vo/`) dan memverifikasi durasi total episode (~2:20 - 2:30)!
4. SUBTITEL DINAMIS SAFE-ZONE + BADGE RENDAH ANTI-TUTUP WAJAH + BGM & SFX BEBAS HAK CIPTA.
"""

import argparse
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
RENDER_DIR = REPO_ROOT / "render" / "part-02"
VEO_DIR = RENDER_DIR / "veo_clips"
DC_DIR = RENDER_DIR / "directors_cut_work"
OUT_MP4 = RENDER_DIR / "PART_02_VEO3_FINAL_SHORTS.mp4"

# 1 Karakter = 1 Suara Permanen Terkunci (SAMA PERSIS dengan Part 1 + 3 Karakter Baru!)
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
    # === 3 SUARA BARU TERKUNCI PERMANEN MULAI PART 2 ===
    "ALICE": {
        "voice": "id-ID-GadisNeural",
        "rate": "+12%",
        "pitch": "-9Hz",
        "af": "lowshelf=g=3:f=220,highpass=f=100,aecho=0.8:0.78:45:0.16,acompressor=threshold=-18dB:ratio=2.5,volume=1.18",
        "color": "#C2185B",
    },
    "TIGREAL": {
        "voice": "id-ID-ArdiNeural",
        "rate": "+10%",
        "pitch": "-18Hz",
        "af": "lowshelf=g=4:f=130,highpass=f=70,aecho=0.8:0.76:50:0.18,acompressor=threshold=-18dB:ratio=3,volume=1.24",
        "color": "#8D6E63",
    },
    "MIYA": {
        "voice": "id-ID-GadisNeural",
        "rate": "+15%",
        "pitch": "+6Hz",
        "af": "treble=g=2:f=3200,highpass=f=110,aecho=0.8:0.78:45:0.14,acompressor=threshold=-18dB:ratio=2.5,volume=1.16",
        "color": "#29B6F6",
    },
}

# 100% LINEAR 19-BEAT TIMELINE (18 Unique Veo Clips; tiap beat punya nuansa emosi VO & akustik ruang spesifik!)
SHOTS = [
    # === SCENE 1: HOOK — PENGHINAAN DI DEPAN 1.000 MAHASISWA ===
    {
        "id": "01",
        "clip": "01_S01_01_red_folder_drop.mp4",
        "clip_start": 0.0,
        "vo_delay": 0.30,
        "speaker": "SENIOR_PANITIA",
        "emotion": "angkuh_lantang_mic_aula",
        "rate_override": "+15%",
        "pitch_override": "+8Hz",
        "mood": "shock",
        "top_hook": "DITUDUH PEMALSU DOKUMEN DI DEPAN 1.000 MAHASISWA?!",
        "badge": "LANJUTAN PART 1 — AULA BESAR OSPEK",
        "sfx": "slap_hit",
        "veo_amb_vol": 0.30,
        "text": "Lesley Vance! Hasil verifikasi pagi ini menyatakan data nilai dan berkas beasiswamu terindikasi palsu!",
    },
    {
        "id": "02",
        "clip": "02_S01_02_senior_point_stage.mp4",
        "clip_start": 0.30,
        "vo_delay": 0.08,
        "speaker": "SENIOR_PANITIA",
        "emotion": "mengusir_sombong_tegas",
        "rate_override": "+17%",
        "pitch_override": "+9Hz",
        "mood": "tension",
        "badge": None,
        "sfx": None,
        "veo_amb_vol": 0.0,
        "text": "Kampus ini bukan tempat untuk penipu! Silakan keluar dari aula sekarang juga!",
    },
    {
        "id": "03",
        "clip": "03_S01_03_lesley_high_angle_spotlight.mp4",
        "clip_start": 0.0,
        "vo_delay": 0.20,
        "speaker": "NARATOR",
        "emotion": "tegang_mencekam",
        "rate_override": "+10%",
        "pitch_override": "-5Hz",
        "mood": "tension",
        "badge": None,
        "sfx": "boom_low",
        "veo_amb_vol": 0.25,
        "text": "Seketika, seribu pasang mata menatap tajam ke arah Lesley. Bagi anak-anak konglomerat di ruangan ini, anak beasiswa yang dituduh curang adalah tontonan paling memalukan.",
    },
    # === SCENE 2: ESKALASI — PERLAWANAN LESLEY & TIPU DAYA ALICE ===
    {
        "id": "04",
        "clip": "04_S02_01_lesley_hold_folder_defiant.mp4",
        "clip_start": 0.30,
        "vo_delay": 0.08,
        "speaker": "LESLEY",
        "emotion": "berani_menantang_lantang",
        "rate_override": "+12%",
        "pitch_override": "+1Hz",
        "af_override": "highpass=f=90,treble=g=2:f=3200,aecho=0.8:0.78:40:0.12,acompressor=threshold=-18dB:ratio=2.8,volume=1.20",
        "mood": "tension",
        "badge": None,
        "sfx": None,
        "veo_amb_vol": 0.0,
        "text": "Saya lulus tes beasiswa murni dan punya nilai resmi! Kalau kampus ini menuduh saya memalsukan berkas... tunjukkan buktinya sekarang!",
    },
    {
        "id": "05",
        "clip": "05_S02_02_alice_step_mic_3quarter.mp4",
        "clip_start": 0.30,
        "vo_delay": 0.12,
        "speaker": "ALICE",
        "emotion": "pura_pura_lembut_kasihan",
        "rate_override": "+6%",
        "pitch_override": "-6Hz",
        "mood": "mystery",
        "badge": "ALICE — Wakil Rektor (Ramah di Luar, Licik di Dalam)",
        "badge_low": True,
        "sfx": "whoosh",
        "veo_amb_vol": 0.0,
        "text": "Aduh, Nak Lesley... jangan emosi dulu. Ibu tahu pasti berat bagi keluarga kurang mampu untuk masuk ke kampus ini.",
    },
    {
        "id": "06",
        "clip": "06_S02_03_alice_ecu_45deg_threat.mp4",
        "clip_start": 0.25,
        "vo_delay": 0.08,
        "speaker": "ALICE",
        "emotion": "sindiran_dingin_mengancam_polisi",
        "rate_override": "+5%",
        "pitch_override": "-11Hz",
        "mood": "mystery",
        "badge": None,
        "sfx": None,
        "veo_amb_vol": 0.0,
        "text": "Demi menjaga nama baik Yayasan Paxley, lebih baik kamu mengundurkan diri baik-baik hari ini... sebelum kami laporkan ke polisi.",
    },
    {
        "id": "07",
        "clip": "07_S02_04_chou_stand_protest.mp4",
        "clip_start": 0.25,
        "vo_delay": 0.08,
        "speaker": "CHOU",
        "emotion": "marah_membela_meledak",
        "rate_override": "+20%",
        "pitch_override": "+15Hz",
        "af_override": "treble=g=3:f=2800,highpass=f=105,aecho=0.8:0.78:45:0.14,acompressor=threshold=-18dB:ratio=2.8,volume=1.22",
        "mood": "tension",
        "badge": "CHOU — Sahabat Anak Beasiswa",
        "sfx": "whoosh",
        "veo_amb_vol": 0.0,
        "text": "Eh, nggak bisa gitu dong, Bu! Masa baru dituduh sepihak langsung disuruh keluar?! Mana keadilannya?!",
    },
    {
        "id": "08",
        "clip": "08_S02_05_alice_cold_dutch_cu.mp4",
        "clip_start": 0.25,
        "vo_delay": 0.10,
        "speaker": "ALICE",
        "emotion": "beku_tajam_mengintimidasi",
        "rate_override": "+1%",
        "pitch_override": "-12Hz",
        "mood": "shock",
        "badge": None,
        "sfx": "boom_low",
        "veo_amb_vol": 0.0,
        "text": "Mahasiswa baru di barisan tengah... kamu mau berkas beasiswamu ikut diperiksa juga?",
    },
    {
        "id": "09",
        "clip": "09_S02_06_chou_frozen_reaction.mp4",
        "clip_start": 0.0,
        "vo_delay": 0.20,
        "speaker": "NARATOR",
        "emotion": "mencekam_menekan",
        "rate_override": "+9%",
        "pitch_override": "-5Hz",
        "mood": "shock",
        "badge": None,
        "sfx": None,
        "veo_amb_vol": 0.18,
        "text": "Chou langsung terdiam kaku. Di bawah senyum manis Wakil Rektor Alice, satu kalimat saja cukup menghancurkan masa depan siapa pun di ruangan itu...",
    },
    {
        "id": "10",
        "clip": "10_S02_07_aamon_vip_profile.mp4",
        "clip_start": 0.0,
        "vo_delay": 0.15,
        "speaker": "NARATOR",
        "emotion": "dingin_misterius",
        "rate_override": "+6%",
        "pitch_override": "-6Hz",
        "mood": "grand_mystery",
        "badge": "AAMON PAXLEY — Ketua Yayasan (Kursi VIP)",
        "sfx": None,
        "veo_amb_vol": 0.15,
        "text": "...sementara di kursi VIP panggung, Aamon Paxley hanya duduk diam menonton tanpa berkedip sedikit pun.",
    },
    # === SCENE 3: THE TURN — INTERVENSI PAK TIGREAL & MIYA ===
    {
        "id": "11",
        "clip": "11_S03_01_tigreal_hero_entrance.mp4",
        "clip_start": 0.25,
        "vo_delay": 0.10,
        "speaker": "TIGREAL",
        "emotion": "bass_memotong_berwibawa",
        "rate_override": "+8%",
        "pitch_override": "-19Hz",
        "mood": "heroic",
        "badge": "PAK TIGREAL — Kepala Kemahasiswaan (Dosen Disiplin)",
        "sfx": "crash_boom",
        "veo_amb_vol": 0.0,
        "text": "Tunggu sebentar, Bu Wakil Rektor! Berdasarkan pasal disiplin Universitas Land of Dawn, mahasiswa tidak bisa dicoret sepihak tanpa Sidang Komite Pembuktian!",
    },
    {
        "id": "12",
        "clip": "12_S03_02_miya_bem_3quarter.mp4",
        "clip_start": 0.25,
        "vo_delay": 0.10,
        "speaker": "MIYA",
        "emotion": "tenang_tegas_berwibawa",
        "rate_override": "+12%",
        "pitch_override": "+5Hz",
        "mood": "heroic",
        "badge": "MIYA — Ketua BEM Universitas Land of Dawn",
        "sfx": None,
        "veo_amb_vol": 0.0,
        "text": "Benar, Bu. Sebagai Ketua BEM, saya menyaksikan data Lesley lolos verifikasi minggu lalu. Lesley berhak mendapat tiga hari untuk pembuktian!",
    },
    {
        "id": "13",
        "clip": "13_S03_03_alice_stiff_smile_cu.mp4",
        "clip_start": 0.25,
        "vo_delay": 0.10,
        "speaker": "ALICE",
        "emotion": "menahan_geram_ultimatum",
        "rate_override": "+9%",
        "pitch_override": "-10Hz",
        "mood": "tension",
        "badge": None,
        "badge_low": True,
        "sfx": None,
        "veo_amb_vol": 0.0,
        "text": "Baiklah, kalau Pak Tigreal dan Ketua BEM bersikeras. Tiga hari! Jika gagal membawa bukti kuat, Lesley Vance... kamu keluar selamanya!",
    },
    {
        "id": "14",
        "clip": "14_S03_04_lesley_backlit_relief.mp4",
        "clip_start": 0.0,
        "vo_delay": 0.20,
        "speaker": "NARATOR",
        "emotion": "lega_lalu_menegang",
        "rate_override": "+11%",
        "pitch_override": "-3Hz",
        "mood": "warm_mystery",
        "badge": None,
        "sfx": "whoosh",
        "veo_amb_vol": 0.18,
        "text": "Untuk pertama kalinya, tameng kekuasaan Alice tertahan! Namun waktu tiga hari sangat sempit untuk melawan penguasa kampus. Begitu acara selesai...",
    },
    # === SCENE 4: CLIFFHANGER — HADANGAN GUSION DI KORIDOR SEPI ===
    {
        "id": "15",
        "clip": "15_S04_01_lesley_corridor_pillar.mp4",
        "clip_start": 0.0,
        "vo_delay": 0.25,
        "speaker": "LESLEY_BATIN",
        "emotion": "lelah_rapuh_bergetar_sendirian",
        "rate_override": "+3%",
        "pitch_override": "-2Hz",
        "af_override": "highpass=f=180,lowpass=f=5400,aecho=0.8:0.76:60|120:0.32|0.18,volume=1.08",
        "mood": "warm_mystery",
        "top_label": "USAI ACARA OSPEK — KORIDOR KAMPUS SEPI",
        "badge": None,
        "sfx": None,
        "veo_amb_vol": 0.22,
        "text": "Tiga hari... bagaimana caranya aku mencari bukti di kampus sebesar ini sendirian?",
    },
    {
        "id": "16",
        "clip": "16_S04_02_gusion_hand_envelope_macro.mp4",
        "clip_start": 0.0,
        "vo_delay": 0.25,
        "speaker": "GUSION",
        "emotion": "singkat_dingin_datar",
        "rate_override": "+4%",
        "pitch_override": "-7Hz",
        "mood": "mystery",
        "badge": None,
        "sfx": "whoosh",
        "veo_amb_vol": 0.20,
        "text": "Nih. Ambil.",
    },
    {
        "id": "17",
        "clip": "17_S04_03_lesley_whip_up_shock.mp4",
        "clip_start": 0.25,
        "vo_delay": 0.08,
        "speaker": "LESLEY",
        "emotion": "kaget_syok_spontan",
        "rate_override": "+17%",
        "pitch_override": "+4Hz",
        "af_override": "highpass=f=100,acompressor=threshold=-18dB:ratio=2.4,volume=1.18",
        "mood": "mystery",
        "badge": None,
        "sfx": "heartbeat",
        "veo_amb_vol": 0.0,
        "text": "Gusion?! Apa ini?!",
    },
    {
        "id": "18",
        "clip": "18_S04_04_gusion_corridor_backlit.mp4",
        "clip_start": 0.25,
        "vo_delay": 0.08,
        "speaker": "GUSION",
        "emotion": "dingin_tenang_tsundere_serius",
        "rate_override": "+7%",
        "pitch_override": "-7Hz",
        "mood": "cliffhanger",
        "badge": "GUSION PAXLEY — Putra Pewaris Yayasan",
        "badge_low": True,
        "sfx": None,
        "veo_amb_vol": 0.0,
        "text": "Catatan jam akses ruang administrasi pagi tadi. Jangan salah paham... aku nggak peduli sama urusanmu. Aku cuma benci melihat permainan kotor di kampus keluargaku sendiri.",
    },
    {
        "id": "19",
        "clip": "18_S04_04_gusion_corridor_backlit.mp4",
        "clip_start": 4.20,
        "vo_delay": 0.15,
        "speaker": "NARATOR",
        "emotion": "cliffhanger_misteri_menggantung",
        "rate_override": "+4%",
        "pitch_override": "-7Hz",
        "mood": "cliffhanger",
        "badge": None,
        "sfx": "cliffhanger_boom",
        "veo_amb_vol": 0.12,
        "text": "Bantuan dari musuh sendiri... atau justru jebakan baru dari Keluarga Paxley?!",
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
        "warm_mystery": ([220.00, 261.63, 329.63], 0.11, 0.7),
        "tension": ([146.83, 174.61, 207.65], 0.13, 2.3),
        "mystery": ([130.81, 155.56, 196.00], 0.13, 1.0),
        "grand_mystery": ([110.00, 164.81, 220.00, 261.63], 0.13, 0.8),
        "heroic": ([196.00, 246.94, 293.66, 392.00], 0.13, 1.4),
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
    f_badge = load_font(25, True)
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
    f_sub = load_font(33, True)
    draw.text((SAFE_CX, 810), "BERSAMBUNG", font=f_big, fill=(255, 213, 79), anchor="mm")
    draw.text((SAFE_CX, 892), "KE PART 3...", font=f_big, fill=(255, 255, 255), anchor="mm")
    draw.text((SAFE_CX, 990), "Gusion beneran bantu... atau jebakan?!", font=f_sub, fill=(220, 220, 220), anchor="mm")
    png = out_mp4.with_suffix(".png")
    im.save(png)
    subprocess.run([
        "ffmpeg", "-y", "-loop", "1", "-i", str(png),
        "-t", "2.0", "-r", str(FPS),
        "-c:v", "libx264", "-preset", "fast", "-crf", "20", "-pix_fmt", "yuv420p", "-an",
        str(out_mp4),
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


async def main(vo_only: bool = False):
    DC_DIR.mkdir(parents=True, exist_ok=True)
    vo_dir = DC_DIR / "vo"
    vo_dir.mkdir(exist_ok=True)
    seg_dir = DC_DIR / "segs"
    seg_dir.mkdir(exist_ok=True)

    print("1/4 Generating 100% consistent locked Indonesian VO for Part 2...", flush=True)
    timeline = []
    cur_t = 0.0
    for s in SHOTS:
        vo_wav = vo_dir / f"vo_{s['id']}_{s['speaker']}.wav"
        eff_cfg = dict(VOICES[s["speaker"]])
        if s.get("rate_override"):
            eff_cfg["rate"] = s["rate_override"]
        if s.get("pitch_override"):
            eff_cfg["pitch"] = s["pitch_override"]
        if s.get("af_override"):
            eff_cfg["af"] = s["af_override"]
        await gen_vo(s["text"], eff_cfg, vo_wav)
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

    total_video_dur = cur_t + 2.0  # + endcard
    mins, secs = int(total_video_dur // 60), int(total_video_dur % 60)
    print(f"[VO READY] Total Estimasi Durasi Part 2: {total_video_dur:.2f}s ({mins}:{secs:02d})", flush=True)

    if vo_only:
        return

    missing = [s["clip"] for s in SHOTS if not (VEO_DIR / s["clip"]).exists()]
    if missing:
        raise FileNotFoundError(f"Klip Veo 3.1 Part 2 belum lengkap di {VEO_DIR}: {missing}")

    print(f"2/4 Rendering 19 video segments with phrase-synced Safe-Zone subtitles (Total: {total_video_dur:.2f}s)...", flush=True)
    concat_segs = []
    for entry in timeline:
        src_mp4 = VEO_DIR / entry["clip"]
        src_dur = probe_duration(src_mp4)
        avail = max(0.8, src_dur - entry["clip_start"])
        seg_dur = entry["dur"]

        pts = min(1.25, max(1.0, seg_dur / avail))
        loop_args = ["-stream_loop", "1"] if seg_dur > (avail * pts) else []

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

        if entry.get("sfx"):
            sfx = synth_sfx(entry["sfx"])
            s0 = int(entry["start"] * SR)
            s1 = min(n_samples, s0 + len(sfx))
            master[s0:s1] += sfx[: s1 - s0]

        _, vo_raw = wavfile.read(entry["vo_wav"])
        vo_f = vo_raw.astype(np.float64) / 32768.0
        v0 = int(entry["vo_start"] * SR)
        v1 = min(n_samples, v0 + len(vo_f))
        master[v0:v1] *= 0.62
        master[v0:v1] += vo_f[: v1 - v0] * 0.96

    peak = np.max(np.abs(master))
    if peak > 0.94:
        master = np.tanh(master / peak * 1.15) * 0.92
    master_wav = DC_DIR / "master_audio.wav"
    wavfile.write(str(master_wav), SR, (master * 32767.0).astype(np.int16))

    print("4/4 Muxing Final Director's Cut Part 2 MP4 (1080x1920)...", flush=True)
    subprocess.run([
        "ffmpeg", "-y", "-i", str(video_only), "-i", str(master_wav),
        "-c:v", "libx264", "-preset", "medium", "-crf", "22", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart",
        str(OUT_MP4),
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    dur_final = probe_duration(OUT_MP4)
    sz_mb = OUT_MP4.stat().st_size / (1024 * 1024)
    print(f"[OK] DIRECTOR'S CUT PART 2 SELESAI! -> {OUT_MP4} ({dur_final:.2f}s = {int(dur_final//60)}:{int(dur_final%60):02d}, {sz_mb:.2f} MB)", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--vo-only", action="store_true", help="Hanya generate 19 klip VO terkunci & cek total durasi episode")
    args = parser.parse_args()
    asyncio.run(main(vo_only=args.vo_only))
