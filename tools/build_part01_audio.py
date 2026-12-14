#!/usr/bin/env python3
"""
Audio Production Engine — Part 01 ("Uangmu Nggak Bisa Beli Harga Diriku!")
Menghasilkan:
1. Audio VO terpisah per pembicara (Narator vs Lesley vs Gusion vs Chou vs Aamon vs Senior Panitia)
   menggunakan Microsoft Edge Neural TTS + efek akustik (Light Reverb untuk suara batin,
   PA Auditorium Reverb untuk panggung Aula Besar).
2. BGM Sinematik 100% Bebas Hak Cipta (sintesis polifonik 48kHz stereo berubah mood per scene)
   + SFX C-Drama (Camera Crash Impact, Tabrakan, Heartbeat, Cliffhanger Sub-Bass Boom).
3. Master audio stereo `render/part-01/part01_master_audio.wav` + `render/part-01/timeline.json`
   dengan timestamp eksak untuk rendering video 1080x1920 dan subtitel Safe Zone.
"""

import asyncio
import json
import math
import subprocess
from pathlib import Path
import numpy as np
from scipy.io import wavfile
import edge_tts

SR = 48000
REPO_ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = REPO_ROOT / "render" / "part-01"
VO_DIR = OUT_DIR / "vo_clips"

# Locked Voice Casting for Part 1 (STRICTLY separated Narrator vs Characters)
VOICE_MAP = {
    "NARATOR": {
        "voice": "en-US-BrianMultilingualNeural",
        "rate": "+12%",
        "pitch": "-4Hz",
        "af": "lowshelf=g=3:f=140,highpass=f=70,acompressor=threshold=-18dB:ratio=3:attack=5:release=60,volume=1.18",
        "badge": None,
        "badge_color": "#FFD54F",
    },
    "LESLEY": {
        "voice": "id-ID-GadisNeural",
        "rate": "+16%",
        "pitch": "+0Hz",
        "af": "highpass=f=90,acompressor=threshold=-18dB:ratio=2.5:attack=5:release=50,volume=1.12",
        "badge": "LESLEY VANCE — Mahasiswi Beasiswa",
        "badge_color": "#F06292",
    },
    "LESLEY_BATIN": {
        "voice": "id-ID-GadisNeural",
        "rate": "+14%",
        "pitch": "-1Hz",
        "af": "highpass=f=200,lowpass=f=6000,aecho=0.8:0.75:55|110:0.28|0.16,volume=1.08",
        "badge": "LESLEY (Dalam Hati)",
        "badge_color": "#F48FB1",
    },
    "GUSION": {
        "voice": "id-ID-ArdiNeural",
        "rate": "+10%",
        "pitch": "-6Hz",
        "af": "lowshelf=g=2:f=160,highpass=f=75,acompressor=threshold=-18dB:ratio=2.5,volume=1.15",
        "badge": "GUSION PAXLEY — Putra Pewaris Yayasan",
        "badge_color": "#42A5F5",
    },
    "CHOU": {
        "voice": "id-ID-ArdiNeural",
        "rate": "+20%",
        "pitch": "+13Hz",
        "af": "treble=g=2.5:f=2800,highpass=f=100,acompressor=threshold=-18dB:ratio=2.5,volume=1.15",
        "badge": "CHOU — Anak Beasiswa Olahraga",
        "badge_color": "#FFA726",
    },
    "AAMON": {
        "voice": "id-ID-ArdiNeural",
        "rate": "+2%",
        "pitch": "-14Hz",
        "af": "lowshelf=g=3:f=130,highpass=f=180,lowpass=f=5200,aecho=0.8:0.78:65|130:0.30|0.16,volume=1.22",
        "badge": "AAMON PAXLEY — Ketua Yayasan",
        "badge_color": "#5C6BC0",
    },
    "SENIOR_PANITIA": {
        "voice": "id-ID-ArdiNeural",
        "rate": "+16%",
        "pitch": "+7Hz",
        "af": "highpass=f=280,lowpass=f=4200,aecho=0.8:0.75:60:0.28,volume=1.18",
        "badge": "SENIOR PANITIA OSPEK",
        "badge_color": "#EF5350",
    },
}

# Full Part 1 Script Timeline (C-Drama Gaya A, target ~2:05 - 2:20)
SCRIPT_BEATS = [
    # SCENE 1: HOOK (0:00 - ~0:11)
    {
        "id": "01",
        "scene": 1,
        "mood": "hook",
        "shot": "shot_01_camera_drop",
        "motion": "snap_zoom",
        "speaker": "GUSION",
        "show_badge": "GUSION PAXLEY — Putra Pewaris Yayasan",
        "top_hook": "HARI PERTAMA KULIAH... CARI MASALAH DENGAN PEWARIS KAMPUS?!",
        "sfx": "crash_boom",
        "pre_pad": 0.45,
        "post_pad": 0.35,
        "text": "Kalau nggak sanggup ganti rugi, lain kali jalan pakai mata.",
    },
    {
        "id": "02",
        "scene": 1,
        "mood": "hook",
        "shot": "shot_03_lesley_glare",
        "motion": "push_in",
        "speaker": "LESLEY",
        "show_badge": "LESLEY VANCE — Mahasiswi Beasiswa",
        "top_hook": "HARI PERTAMA KULIAH... CARI MASALAH DENGAN PEWARIS KAMPUS?!",
        "sfx": None,
        "pre_pad": 0.15,
        "post_pad": 0.55,
        "text": "Dan kalau punya uang sebanyak itu... tolong beli sedikit sopan santun.",
    },
    # SCENE 2: KONTEKS KILAT — GERBANG & MISI LESLEY
    {
        "id": "03",
        "scene": 2,
        "mood": "warm",
        "shot": "shot_04_lesley_gate",
        "motion": "slow_push",
        "speaker": "NARATOR",
        "top_label": "30 MENIT SEBELUMNYA — GERBANG UNIVERSITAS LAND OF DAWN",
        "show_badge": "LESLEY VANCE — Mahasiswi Beasiswa Penuh",
        "sfx": "whoosh",
        "pre_pad": 0.35,
        "post_pad": 0.45,
        "text": "Tiga puluh menit sebelumnya... ini adalah Universitas Land of Dawn. Kampus paling bergengsi yang biasanya hanya diisi anak-anak konglomerat. Dan gadis ini adalah Lesley Vance, satu dari sedikit mahasiswa yang masuk lewat jalur beasiswa penuh.",
    },
    {
        "id": "04",
        "scene": 2,
        "mood": "warm_mystery",
        "shot": "shot_04_lesley_gate",
        "motion": "pan_up",
        "speaker": "LESLEY_BATIN",
        "top_label": "PESAN HARLEY: Semangat kuliahnya Kak! Jangan lupa makan!",
        "sfx": None,
        "pre_pad": 0.30,
        "post_pad": 0.55,
        "text": "Tenang aja, Harley... Kakak pasti jaga beasiswa ini. Ayah... akhirnya aku sampai di tempat terakhir Ayah bekerja sebelum kecelakaan lima tahun lalu. Aku janji, aku akan cari tahu apa yang sebenarnya disembunyikan kampus ini.",
    },
    # SCENE 3: ESKALASI — TABRAKAN & PENGHINAAN UANG
    {
        "id": "05",
        "scene": 3,
        "mood": "tension",
        "shot": "shot_01_camera_drop",
        "motion": "snap_zoom",
        "speaker": "NARATOR",
        "sfx": "crash_boom",
        "pre_pad": 0.35,
        "post_pad": 0.35,
        "text": "Namun baru sepuluh langkah masuk gedung utama, nasib langsung mempertemukan Lesley dengan orang paling berbahaya di kampus ini.",
    },
    {
        "id": "06",
        "scene": 3,
        "mood": "tension",
        "shot": "shot_03_lesley_glare",
        "motion": "static_drift",
        "speaker": "LESLEY",
        "sfx": None,
        "pre_pad": 0.20,
        "post_pad": 0.30,
        "text": "Aduh! Maaf, aku beneran nggak sengaja... kameraku!",
    },
    {
        "id": "07",
        "scene": 3,
        "mood": "tension",
        "shot": "shot_02_gusion_cold",
        "motion": "push_in",
        "speaker": "GUSION",
        "show_badge": "GUSION PAXLEY — Putra Pewaris Yayasan",
        "sfx": None,
        "pre_pad": 0.25,
        "post_pad": 0.30,
        "text": "Serius? Pagi-pagi udah ada aja yang cari perhatian.",
    },
    {
        "id": "08",
        "scene": 3,
        "mood": "tension",
        "shot": "shot_03_lesley_glare",
        "motion": "push_in",
        "speaker": "LESLEY",
        "sfx": None,
        "pre_pad": 0.20,
        "post_pad": 0.30,
        "text": "Cari perhatian? Aku kan udah minta maaf! Lagi pula kamu juga jalan sambil nggak lihat depan.",
    },
    {
        "id": "09",
        "scene": 3,
        "mood": "tension",
        "shot": "shot_05_gusion_money",
        "motion": "slow_push",
        "speaker": "GUSION",
        "sfx": "whoosh",
        "pre_pad": 0.25,
        "post_pad": 0.35,
        "text": "Oh... anak beasiswa. Pantesan buru-buru banget. Udah, ambil uang ini. Beli kamera baru yang lebih layak.",
    },
    {
        "id": "10",
        "scene": 3,
        "mood": "tension",
        "shot": "shot_03_lesley_glare",
        "motion": "snap_zoom",
        "speaker": "LESLEY",
        "sfx": "slap_hit",
        "pre_pad": 0.25,
        "post_pad": 0.55,
        "text": "Simpan uangmu! Kamera ini peninggalan ayahku... nggak semua hal di dunia ini bisa kamu beli pakai isi dompetmu!",
    },
    # SCENE 4: MUNCULNYA CHOU & NAMA PAXLEY
    {
        "id": "11",
        "scene": 4,
        "mood": "light",
        "shot": "shot_06_chou_enter",
        "motion": "slow_push",
        "speaker": "CHOU",
        "show_badge": "CHOU — Anak Beasiswa (Jurusan Olahraga)",
        "sfx": "whoosh",
        "pre_pad": 0.30,
        "post_pad": 0.30,
        "text": "Waduh, waduh, santai dong Bro! Baru hari pertama ospek masa udah mau duel? Nanti keburu disemprot Pak Tigreal loh!",
    },
    {
        "id": "12",
        "scene": 4,
        "mood": "light",
        "shot": "shot_02_gusion_cold",
        "motion": "pull_back",
        "speaker": "GUSION",
        "sfx": None,
        "pre_pad": 0.25,
        "post_pad": 0.35,
        "text": "Buang-buang waktu.",
    },
    {
        "id": "13",
        "scene": 4,
        "mood": "light",
        "shot": "shot_06_chou_enter",
        "motion": "static_drift",
        "speaker": "CHOU",
        "sfx": None,
        "pre_pad": 0.25,
        "post_pad": 0.35,
        "text": "Gila, kamu berani banget ngelawan Gusion Paxley! Satu kampus aja nggak ada yang berani tatap mata sama dia. Kenalin, aku Chou, sama-sama kaum beasiswa!",
    },
    {
        "id": "14",
        "scene": 4,
        "mood": "mystery",
        "shot": "shot_03_lesley_glare",
        "motion": "snap_zoom",
        "speaker": "LESLEY",
        "sfx": "boom_low",
        "pre_pad": 0.30,
        "post_pad": 0.55,
        "text": "Tunggu... tadi kamu bilang nama belakangnya... Paxley?",
    },
    # SCENE 5: THE TURN & CLIFFHANGER — AULA OSPEK
    {
        "id": "15",
        "scene": 5,
        "mood": "grand_mystery",
        "shot": "shot_07_aamon_podium",
        "motion": "slow_push",
        "speaker": "NARATOR",
        "top_label": "AULA BESAR UNIVERSITAS LAND OF DAWN",
        "sfx": "whoosh",
        "pre_pad": 0.30,
        "post_pad": 0.35,
        "text": "Namun kejutan sebenarnya... baru menunggu di Aula Ospek.",
    },
    {
        "id": "16",
        "scene": 5,
        "mood": "grand_mystery",
        "shot": "shot_07_aamon_podium",
        "motion": "push_in",
        "speaker": "AAMON",
        "show_badge": "AAMON PAXLEY — Ketua Yayasan (Kakak Gusion)",
        "sfx": None,
        "pre_pad": 0.25,
        "post_pad": 0.45,
        "text": "Selamat datang di Universitas Land of Dawn. Sebagai Ketua Yayasan Paxley, saya pastikan kampus ini hanya menerima mahasiswa terbaik.",
    },
    {
        "id": "17",
        "scene": 5,
        "mood": "shock",
        "shot": "shot_08_pin_insert",
        "motion": "snap_zoom",
        "speaker": "LESLEY_BATIN",
        "sfx": "heartbeat",
        "pre_pad": 0.35,
        "post_pad": 0.45,
        "text": "Pin pedang perak itu... sama persis dengan foto terakhir Ayah sebelum kecelakaan!",
    },
    {
        "id": "18",
        "scene": 5,
        "mood": "cliffhanger",
        "shot": "shot_09_lesley_shock_aula",
        "motion": "push_in",
        "speaker": "SENIOR_PANITIA",
        "show_badge": "PENGUMUMAN DARURAT PANITIA OSPEK",
        "sfx": "boom_low",
        "pre_pad": 0.30,
        "post_pad": 0.45,
        "text": "Perhatian! Sebelum acara dimulai, untuk mahasiswa baru bernama Lesley Vance, harap segera maju ke depan. Berkas beasiswamu... resmi dibekukan hari ini!",
    },
    {
        "id": "19",
        "scene": 5,
        "mood": "cliffhanger",
        "shot": "shot_10_alice_smirk",
        "motion": "snap_zoom",
        "speaker": "NARATOR",
        "show_badge": "ALICE — Wakil Rektor",
        "top_label": "BERSAMBUNG KE PART 2...",
        "sfx": "cliffhanger_boom",
        "pre_pad": 0.35,
        "post_pad": 1.60,
        "text": "Baru satu jam menginjak kampus ini... siapa yang menjebak Lesley?!",
    },
]


async def generate_tts_line(text: str, voice: str, rate: str, pitch: str, out_mp3: Path):
    communicate = edge_tts.Communicate(text=text, voice=voice, rate=rate, pitch=pitch)
    await communicate.save(str(out_mp3))


def run_ffmpeg(cmd: list):
    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"FFmpeg failed:\n{' '.join(cmd)}\n{res.stderr}")


def get_duration(wav_path: Path) -> float:
    sr, data = wavfile.read(str(wav_path))
    return len(data) / float(sr)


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
        snap = np.random.randn(len(t)) * np.exp(-t * 28.0) * 0.7
        thump = np.sin(2 * np.pi * 95 * t) * np.exp(-t * 12.0) * 0.65
        sig = (snap + thump) * 0.72
        return np.stack([sig, sig], axis=1)
    if kind == "whoosh":
        dur = 0.42
        t = np.linspace(0, dur, int(SR * dur), endpoint=False)
        env = np.sin(np.pi * t / dur) ** 2
        noise = np.random.randn(len(t))
        # simple low-pass sweep approximation
        kernel = np.ones(18) / 18.0
        smooth = np.convolve(noise, kernel, mode="same")
        sig = smooth * env * 0.35
        return np.stack([sig, sig], axis=1)
    if kind == "boom_low":
        dur = 1.15
        t = np.linspace(0, dur, int(SR * dur), endpoint=False)
        freq = 85 * np.exp(-t * 3.0) + 28
        sig = np.sin(2 * np.pi * np.cumsum(freq) / SR) * np.exp(-t * 2.8) * 0.75
        return np.stack([sig, sig], axis=1)
    if kind == "heartbeat":
        dur = 1.6
        t = np.linspace(0, dur, int(SR * dur), endpoint=False)
        sig = np.zeros_like(t)
        for offset, amp in [(0.05, 0.85), (0.30, 0.55), (0.85, 0.85), (1.10, 0.55)]:
            mask = t >= offset
            dt = t[mask] - offset
            sig[mask] += np.sin(2 * np.pi * (55 * np.exp(-dt * 8) + 28) * dt) * np.exp(-dt * 14) * amp
        # subtle eerie high shimmer
        sig += np.sin(2 * np.pi * 2400 * t) * np.exp(-t * 1.4) * 0.04
        return np.stack([sig, sig], axis=1)
    if kind == "cliffhanger_boom":
        dur = 2.4
        t = np.linspace(0, dur, int(SR * dur), endpoint=False)
        freq = 92 * np.exp(-t * 1.8) + 26
        sub = np.sin(2 * np.pi * np.cumsum(freq) / SR) * np.exp(-t * 1.3) * 0.88
        brass = (np.sin(2 * np.pi * 110 * t) + 0.5 * np.sin(2 * np.pi * 165 * t) + 0.3 * np.sin(2 * np.pi * 220 * t)) * np.exp(-t * 1.5) * 0.25
        sig = np.tanh((sub + brass) * 1.2) * 0.78
        return np.stack([sig, sig], axis=1)
    return np.zeros((1, 2))


def synth_bgm(total_dur: float, segments: list) -> np.ndarray:
    """Synthesizes clean, royalty-free atmospheric C-Drama BGM matched to scene moods."""
    n_samples = int(math.ceil(total_dur * SR))
    t = np.linspace(0, total_dur, n_samples, endpoint=False)
    bgm = np.zeros((n_samples, 2), dtype=np.float64)

    # Chord frequencies (Hz) for cinematic pads
    chords = {
        "hook": ([146.83, 174.61, 220.00], 0.16, 2.0),          # D minor pulse
        "warm": ([261.63, 329.63, 392.00, 493.88], 0.13, 0.5),  # Cmaj7 gentle
        "warm_mystery": ([220.00, 261.63, 329.63], 0.13, 0.7),  # Am emotional
        "tension": ([146.83, 174.61, 207.65], 0.15, 2.4),       # D diminished/minor pulse
        "light": ([293.66, 369.99, 440.00], 0.11, 1.5),         # D major bright
        "mystery": ([130.81, 155.56, 196.00], 0.15, 1.0),       # C minor dark
        "grand_mystery": ([110.00, 164.81, 220.00, 261.63], 0.15, 0.8),  # Am orchestral
        "shock": ([110.00, 155.56, 233.08], 0.16, 2.8),         # tense tritone pad
        "cliffhanger": ([98.00, 146.83, 196.00, 233.08], 0.18, 3.0),  # Gm climax
    }

    for seg in segments:
        s_idx = int(seg["start"] * SR)
        e_idx = min(n_samples, int(seg["end"] * SR))
        if e_idx <= s_idx:
            continue
        seg_t = t[s_idx:e_idx]
        notes, gain, pulse_hz = chords.get(seg["mood"], chords["tension"])
        pad = np.zeros_like(seg_t)
        for idx, f in enumerate(notes):
            detune = 1.0 + (idx - 1) * 0.002
            pad += np.sin(2 * np.pi * f * detune * seg_t) * (0.45 / len(notes))
            pad += np.sin(2 * np.pi * (f * 2.0) * seg_t) * (0.12 / len(notes))
        # gentle rhythmic pulse for tension scenes
        lfo = 0.75 + 0.25 * np.sin(2 * np.pi * pulse_hz * seg_t)
        # soft fade in/out to avoid clicks between scene mood shifts
        fade = min(int(0.25 * SR), (e_idx - s_idx) // 3)
        env = np.ones_like(seg_t)
        if fade > 1:
            env[:fade] = np.linspace(0, 1, fade)
            env[-fade:] = np.linspace(1, 0, fade)
        wave = pad * lfo * env * gain
        bgm[s_idx:e_idx, 0] += wave
        bgm[s_idx:e_idx, 1] += wave * 0.96

    return bgm


async def main():
    VO_DIR.mkdir(parents=True, exist_ok=True)
    print("1/3 Generating separated Indonesian Neural VO clips...")

    timeline = []
    cur_t = 0.0
    for beat in SCRIPT_BEATS:
        cfg = VOICE_MAP[beat["speaker"]]
        raw_mp3 = VO_DIR / f"beat_{beat['id']}_{beat['speaker']}.mp3"
        proc_wav = VO_DIR / f"beat_{beat['id']}_{beat['speaker']}.wav"

        await generate_tts_line(beat["text"], cfg["voice"], cfg["rate"], cfg["pitch"], raw_mp3)

        # Apply speaker-specific acoustic signature + convert to 48kHz stereo WAV
        run_ffmpeg([
            "ffmpeg", "-y", "-i", str(raw_mp3),
            "-af", f"{cfg['af']},aresample={SR}",
            "-ac", "2", "-ar", str(SR),
            str(proc_wav),
        ])
        vo_dur = get_duration(proc_wav)
        seg_start = cur_t
        vo_start = cur_t + beat["pre_pad"]
        vo_end = vo_start + vo_dur
        seg_end = vo_end + beat["post_pad"]

        entry = dict(beat)
        entry["wav"] = str(proc_wav)
        entry["start"] = round(seg_start, 3)
        entry["vo_start"] = round(vo_start, 3)
        entry["vo_end"] = round(vo_end, 3)
        entry["end"] = round(seg_end, 3)
        entry["duration"] = round(seg_end - seg_start, 3)
        entry["badge_color"] = cfg["badge_color"]
        timeline.append(entry)
        cur_t = seg_end
        print(f"  [VO {beat['id']}] {beat['speaker']:14s} | {entry['start']:6.2f}s - {entry['end']:6.2f}s ({vo_dur:.2f}s)")

    total_dur = cur_t
    print(f"2/3 Mixing BGM + SFX + VO tracks (Total Duration: {total_dur:.2f}s)...")

    n_samples = int(math.ceil(total_dur * SR))
    master = synth_bgm(total_dur, timeline)

    # Layer VO (with subtle ducking) + SFX
    for seg in timeline:
        # Place SFX at segment start
        if seg.get("sfx"):
            sfx_wave = synth_sfx(seg["sfx"])
            s0 = int(seg["start"] * SR)
            s1 = min(n_samples, s0 + len(sfx_wave))
            master[s0:s1] += sfx_wave[: s1 - s0]

        # Duck BGM slightly during speech and add crisp VO
        sr, vo_raw = wavfile.read(seg["wav"])
        vo_float = vo_raw.astype(np.float64) / 32768.0
        v0 = int(seg["vo_start"] * SR)
        v1 = min(n_samples, v0 + len(vo_float))
        master[v0:v1] *= 0.65  # auto-duck BGM during VO
        master[v0:v1] += vo_float[: v1 - v0] * 0.95

    # Soft limiter to prevent clipping
    peak = np.max(np.abs(master))
    if peak > 0.94:
        master = np.tanh(master / peak * 1.15) * 0.92

    master_wav = OUT_DIR / "part01_master_audio.wav"
    wavfile.write(str(master_wav), SR, (master * 32767.0).astype(np.int16))

    timeline_json = OUT_DIR / "timeline.json"
    timeline_json.write_text(
        json.dumps({"total_duration": round(total_dur, 3), "segments": timeline}, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    print(f"3/3 [OK] Master Audio: {master_wav} ({total_dur:.2f}s = {int(total_dur//60)}:{int(total_dur%60):02d})")


if __name__ == "__main__":
    asyncio.run(main())
