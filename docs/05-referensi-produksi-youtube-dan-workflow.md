# Referensi Produksi YouTube Shorts & Workflow End-to-End (Standar Drama China Viral)

Dokumen ini merangkum **standar produksi nyata dari channel YouTube AI Short Drama & Chinese Micro-Drama (Duanju / ReelShort / DramaBox)** agar produksi 70 Part *Universitas Land of Dawn* berjalan cepat, bebas glitch, aman hak cipta, dan punya retensi tinggi.

---

## 1. Pipeline Produksi End-to-End (Audio-First → Visual Lock → Assembly)

Berdasarkan referensi workflow kreator AI Drama YouTube paling stabil (**Image Lock → ElevenLabs/TTS → Kling/Veo I2V + Lip-Sync → CapCut/Premiere**), **JANGAN generate video sebelum audio selesai!**

### Tahap A — Kunci Aset Sekali di Awal (Pre-Production)
1. Gunakan **Turnaround Sheet** (`assets/characters/CHAR_*_REF.png`) dan **Lokasi Lock** (`assets/locations/LOC_*.png`) yang sudah disiapkan di repo ini.
2. Sebelum masuk Arc baru (misal Arc 2 untuk Guinevere/Lancelot/Odette), buat turnaround sheet mereka dulu sebelum menulis/generate klip video.

### Tahap B — Produksi Audio Terpisah Duluan (*Audio-First Workflow*)
Mengapa audio duluan? Supaya kamu tahu **durasi eksak tiap kalimat** (misal dialog Lesley = `3,4 detik`, narasi = `5,2 detik`), sehingga kamu generate klip video dengan durasi pas dan *lip-sync* 100% sinkron!
1. Jalankan script otomatis di repo ini:
   ```powershell
   python tools/extract_production_pack.py scripts/arc-01/part-01.md
   ```
   Script akan otomatis memisahkan naskah ke folder `output/part-01/`:
   - `vo_NARATOR.txt` *(khusus Pembaca Narasi — 1 voice model tersendiri)*
   - `vo_LESLEY.txt`, `vo_GUSION.txt`, `vo_CHOU.txt`, dst. *(masing-masing karakter punya file teks & voice model sendiri!)*
   - `shotlist_prompts.csv` *(daftar lengkap scene, prompt gambar, prompt video I2V, dan checklist QC)*
2. Generate audio per file menggunakan **ElevenLabs / Fish Audio / Gemini TTS** dengan profil suara dari `docs/02-kunci-karakter-dan-vo.md`.
3. Untuk baris bertanda `(BATIN)` (monolog dalam hati), tambahkan efek **Light Reverb (15–20% wet)** di editor audio/CapCut agar penonton langsung paham itu suara hati.

### Tahap C — Generate First-Frame & Video (Kling / Veo / Hailuo / Runway)
1. **Generate First-Frame (`9:16`):**
   Masukkan `CHAR_*_REF.png` + `LOC_*.png` sebagai referensi gambar, lalu tempel **Prompt Gambar** dari file `part-XX.md`.
   * *QC Cepat:* Cek mata kanan Lesley (eyepatch!), pin kiri Aamon, 5 jari normal, dan ekspresi cocok sebelum dijadikan video.
2. **Generate Video (`I2V`, 3–5 detik per klip):**
   Upload First-Frame bersih tadi ke **Kling AI (Image-to-Video / Omni Reference)** atau **Veo / Hailuo**, lalu tempel **Prompt Video (I2V)** dari file `part-XX.md`.
3. **Lip-Sync Hanya Pada Klip Dialog:**
   - Klip saat `[VO: NARATOR]` atau `(BATIN)` berbicara → **TIDAK BOLEH di-lip-sync** (mulut karakter tetap diam!).
   - Klip saat `[VO: KARAKTER]` berdialog → masukkan file `.mp3` dialog ke **Kling Lip-Sync / Sync.so / Hedra** untuk sinkronisasi bibir bersih tanpa *mouth flapping glitch*.

### Tahap D — Editing & Polishing di CapCut / Premiere Pro
1. **Susun Timeline Ketat (*Zero Dead Air*):** Potong jeda napas kosong >0,3 detik. Gaya C-Drama Short tidak punya ruang sepi yang membosankan kecuali jeda dramatis disengaja (0,5–1 dtk) sebelum *plot twist*.
2. **Unified Color Grading (Anti-Belang):** Pasang 1 **Adjustment Layer** (LUT sinematik hangat-kontras ringan, intensitas 20–30%) di seluruh timeline agar perbedaan pencahayaan kecil antar klip AI langsung menyatu seperti 1 kamera film!
3. **Overlay Safe Zone PNG:** Gunakan panduan batas piksel YouTube Shorts di bawah ini saat menaruh subtitel dan *badge* nama.

---

## 2. Panduan Safe Zone YouTube Shorts (`1080 × 1920` / `9:16`)

Salah satu kesalahan terbesar kreator pemula adalah menaruh subtitel atau *badge* nama terlalu bawah atau terlalu kanan hingga **tertutup tombol Like/Comment/Judul YouTube Shorts**.

Berdasarkan spesifikasi UI YouTube Shorts (dan aman sekaligus jika di-reupload ke **TikTok & Reels**):

```text
+------------------------------------------+  y = 0 px
|      ZONA ATAS (HINDARI TEKS: 288 px)    |  ← Status bar, tombol Search/Menu
+------------------------------------------+  y = 288 px
|   |                                |     |
|   |   [JUDUL HOOK ATAS: y=320px]   |  R  |
| L |                                |  I  |
| E |       AREA WAJAH & AKSI        |  G  |  ← Kanan: 205 px
| F |      UTAMA (CLOSE-UP/MCU)      |  H  |    (Tombol Like, Comment,
| T |                                |  T  |     Share, Remix, Audio)
|   |   [BADGE NAMA: y=1020px]       |     |
|65 |   [SUBTITEL 2 BARIS: y=1140px] | 205 |
|px |                                | px  |
+------------------------------------------+  y = 1248 px (672 px dari bawah)
|     ZONA BAWAH (HINDARI TEKS: 672 px)    |  ← Nama channel, Judul video,
|                                          |    Tombol Subscribe, Progress Bar
+------------------------------------------+  y = 1920 px
```

### Aturan Penempatan Teks Wajib:
- **Judul Hook (0:00–0:03):** Taruh di `y = 320 – 420 px` (di bawah margin atas 288 px), huruf tebal putih + *background box* merah/hitam agar langsung terbaca dalam 1 detik.
- **Badge Pengenalan Karakter:** Taruh di sisi kiri aman (`x = 75 px`, `y = 980 – 1050 px`), durasi 2,5 detik.
- **Subtitel Utama (Maksimal 2 baris pendek per tampilan):**
  - Posisi vertikal di `y = 1100 – 1220 px` (aman di atas zona bawah 672 px!).
  - **Subtitel `[VO: NARATOR]`:** Warna **Kuning Emas (`#FFD54F`)**, huruf tebal miring/tegak dengan *stroke* hitam tebal + *drop shadow*.
  - **Subtitel `[VO: KARAKTER]`:** Warna **Putih (`#FFFFFF`)** dengan label nama kecil berwarna di atasnya (misal `[LESLEY]` pink, `[GUSION]` biru, `[ALICE]` merah marun).

---

## 3. Paket Sound Design (BGM & SFX Wajib Ala Drama China Viral)

Karena durasi video kita **2:00 – 2:30 (di atas 1 menit)**, **WAJIB gunakan musik 100% Bebas Hak Cipta** (*YouTube Audio Library*, *Pixabay Royalty-Free*, *Epidemic Sound*, atau *Artlist*) agar tidak terkena blokir Content ID global di YouTube Shorts!

### 8 Efek Suara (SFX) Wajib Punya di Folder `assets/audio/`:
1. `sfx_boom_impact.wav` — Dentuman *sub-bass* untuk Hook detik ke-0 dan Cliffhanger akhir.
2. `sfx_whoosh_fast.wav` — Transisi cepat antar adegan atau saat *badge* karakter muncul.
3. `sfx_slap_paper.wav` — Suara map dilempar / tangan menepis uang / pintu dibuka keras.
4. `sfx_heartbeat_tense.wav` — Detak jantung saat Lesley melihat Pin Pedang Perak / dokumen rahasia.
5. `sfx_high_ringing.wav` — Suara denging tipis (*tinnitus*) saat karakter syok berat.
6. `sfx_gasp_crowd.wav` — Bisik-bisik kaget kerumunan mahasiswa di aula/koridor.
7. `sfx_rewind_quick.wav` — Efek *flashback* singkat (*"30 menit sebelumnya..."*).
8. `sfx_error_beep.wav` — Suara *beep* komputer untuk layar CCTV dihapus / hacking.

### 5 Mood BGM Wajib:
1. `bgm_morning_campus.mp3` — Akustik gitar/piano ringan untuk suasana gerbang & komedi Chou.
2. `bgm_tension_pulse.mp3` — *Cello / pulse bass* pelan untuk perdebatan & intimidasi Alice/Aamon.
3. `bgm_sad_piano.mp3` — Piano melankolis untuk kenangan ayah Lesley, Harley, dan Arc 4.
4. `bgm_heroic_turn.mp3` — Orkestra naik saat *The Turn / Face-Slap* (Pak Tigreal, Miya, sidang).
5. `bgm_mystery_dark.mp3` — Synth gelap misterius untuk investigasi Alucard & *cliffhanger*.

---

## 4. Strategi Upload YouTube 70 Part (Agar Viral & Monetisasi Maksimal)

Meniru model sukses channel *Drama Pendek China* di YouTube:

1. **Format Judul Konsisten & Clickable:**
   - Rumus: `[Konflik Emosional Maksimal] | Drama Kampus MLBB Part XX`
   - Contoh:
     - `Dihina Pewaris Kampus di Hari Pertama! | Drama Kampus MLBB Part 1`
     - `Beasiswa Dibekukan Depan 1.000 Orang! | Drama Kampus MLBB Part 2`
     - `Terungkap! Dalang Penghapus CCTV Kampus! | Drama Kampus MLBB Part 3`
2. **Fitur "Related Video" (Video Terkait) di YouTube Shorts:**
   - Setiap kali Part baru rilis, tautkan tombol **Related Video** di Part sebelumnya menuju **Part selanjutnya** (atau ke video **Full Compilation Arc**). Ini menciptakan *binge-watching loop* otomatis!
3. **Playlist Wajib:**
   - Buat 1 Playlist utama: `DRAMA KAMPUS LAND OF DAWN (Part 1 - 70 Tamat)` urut dari Part 1.
   - Buat Playlist per Arc (Arc 1 s/d Arc 7).
4. **Strategi Kompilasi Panjang (Double Revenue!):**
   - Setiap selesai 10 Part (1 Arc ≈ 22–24 menit), gabungkan menjadi 1 video panjang reguler YouTube:
     `FULL ARC 1 (Part 1-10): Dihina di Kampus Elit, Anak Beasiswa Ini Bongkar Rahasia 5 Tahun Lalu! | Drama MLBB`
   - Video kompilasi panjang menghasilkan **RPM iklan jauh lebih tinggi** daripada Shorts tunggal, sementara Shorts bertindak sebagai mesin pencari penonton baru!
5. **Pinned Comment Wajib di Setiap Part:**
   - Selalu sematkan pertanyaan pemicu debat (*"Tim Gusion atau masih curiga sama Aamon? Tulis di bawah!"*) + link Playlist Part selanjutnya.
