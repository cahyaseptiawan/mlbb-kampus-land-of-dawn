# Di Balik Gerbang Universitas Land of Dawn — Series 70 Part (YouTube Shorts)

Repositori produksi resmi untuk serial drama pendek vertikal (`9:16`) bertema **Drama Kampus Mobile Legends: Bang Bang (Modern AU)** berdurasi **2 – 2,5 menit per part**, dirancang dengan struktur ritme **Drama Pendek China (Duanju / Micro-Drama)** dan sistem **Kunci Karakter + Anti-Glitch AI** agar konsisten dari **Part 1 hingga Part 70**.

---

## Spesifikasi Produksi
- **Total Episode:** 70 Part (dibagi ke dalam **7 Arc × 10 Part**)
- **Durasi per Part:** `2:00 – 2:30` (aman masuk YouTube Shorts batas 3 menit & bisa digabung jadi video kompilasi panjang per Arc)
- **Rasio Video:** Vertikal `9:16` (`1080 × 1920`, 24/30 fps)
- **Gaya Visual:** **100% Live-Action Photorealistic C-Drama** (aktor/aktris Asia Timur realistis bergaya drama kampus China/Korea, kamera sinema ARRI Alexa 35mm, bukan anime/3D CGI)
- **Sistem Suara (VO):** **1 VO Narator Khusus** + **VO Karakter Unik Berbeda-beda** untuk setiap hero (tidak pernah tercampur)

---

## Akses Cepat Produksi (Siap Pakai)

- **VIDEO FINAL PART 1 (Full 17 Klip Veo 3.1 Live-Action + Lip-Sync + VO Narator Terpisah, `1080×1920`, `2:02`):** [`render/part-01/PART_01_VEO3_FINAL_SHORTS.mp4`](render/part-01/PART_01_VEO3_FINAL_SHORTS.mp4)
- **Paket Google Flow (Veo 3 / 3.1) PART 01 — 16 Start Frame `9:16` + 10 Potret Ingredient + 18 Prompt + Urutan Edit:** [`google-flow/part-01/GOOGLE_FLOW_PART_01_PROMPTS.md`](google-flow/part-01/GOOGLE_FLOW_PART_01_PROMPTS.md) & [`google-flow/part-01/EDIT_ORDER_VEO3_PART_01.md`](google-flow/part-01/EDIT_ORDER_VEO3_PART_01.md)
- **Buku Narasi & Dialog Lengkap ARC 1 (Part 1 – Part 10):** [`scripts/arc-01/NARASI_DIALOG_FULL_ARC_01.md`](scripts/arc-01/NARASI_DIALOG_FULL_ARC_01.md)
- **Buku Narasi & Dialog Lengkap ARC 2 (Part 11 – Part 20):** [`scripts/arc-02/NARASI_DIALOG_FULL_ARC_02.md`](scripts/arc-02/NARASI_DIALOG_FULL_ARC_02.md)
- **Naskah Lengkap + Prompt Kamera & I2V per Part:** [`scripts/arc-01/`](scripts/arc-01/) & [`scripts/arc-02/`](scripts/arc-02/)
- **File VO Terpisah per Karakter (`vo_NARATOR.txt`, `vo_LESLEY.txt`, `vo_GUSION.txt`, dst.):** [`output/`](output/)

---

## Master Character Reference Gallery (Live-Action C-Drama — Batch 1)

| Karakter | Peran | Master Turnaround Sheet (Locked) |
| :--- | :--- | :--- |
| **Lesley Vance** | Mahasiswi Beasiswa | ![Lesley](assets/characters/CHAR_LESLEY_REF.png) |
| **Gusion Paxley** | Putra Pewaris Yayasan | ![Gusion](assets/characters/CHAR_GUSION_REF.png) |
| **Chou** | Sahabat / Anak Beasiswa Olahraga | ![Chou](assets/characters/CHAR_CHOU_REF.png) |
| **Aamon Paxley** | Ketua Yayasan (Pin Pedang Perak) | ![Aamon](assets/characters/CHAR_AAMON_REF.png) |
| **Alice** | Wakil Rektor (Antagonis Utama) | ![Alice](assets/characters/CHAR_ALICE_REF.png) |

---

## Struktur Repositori

```text
mlbb-kampus-land-of-dawn/
├── README.md                                   # Ringkasan & alur kerja produksi
├── docs/
│   ├── 01-master-roadmap-70-part.md            # Peta besar 70 Part (7 Arc × 10 Part) + benang merah misteri
│   ├── 02-kunci-karakter-dan-vo.md             # Kunci Karakter (Visual Lock, Turnaround Prompt, Lokasi Lock) & VO Casting
│   ├── 03-panduan-drama-china-dan-antiglitch.md# Formula Drama China Short YouTube + SOP Anti-Glitch AI & Subtitle
│   ├── 04-arc-1-outline-part-1-10.md           # Rincian plot Part 1–10 (Hook, Eskalasi, Turn, Cliffhanger)
│   ├── 05-referensi-produksi-youtube-dan-workflow.md # Workflow Kling+ElevenLabs+CapCut, Safe Zone 9:16, BGM/SFX & Strategi Upload
│   └── 06-master-outline-part-11-70.md         # Outline lengkap Part 11 sampai Part 70 (Arc 2–Arc 7)
├── scripts/
│   ├── TEMPLATE-PART.md                        # Template naskah standar untuk Part 11–70
│   └── arc-01/
│       └── part-01.md ... part-10.md           # Naskah Produksi Lengkap FULL ARC 1 (10 Part = ±23 menit)
├── tools/
│   ├── extract_production_pack.py              # Ekstrak otomatis file VO terpisah per karakter + shotlist CSV
│   └── generate_safe_zone_overlay.py           # Generator overlay PNG transparan Safe Zone 1080×1920
├── output/                                     # Hasil otomatis ekstraksi VO per karakter & shotlist CSV (Part 1–10)
└── assets/
    ├── PROMPTS_MASTER_REFERENCE.txt            # Kumpulan prompt siap copy-paste untuk Master Reference Image
    ├── youtube_shorts_safe_zone_1080x1920.png  # Overlay PNG transparan siap pakai di CapCut / Premiere Pro
    ├── characters/                             # Simpan Master Reference Image (Turnaround Sheet) karakter
    ├── locations/                              # Simpan Master Reference Image lokasi kampus
    └── audio/                                  # Simpan file VO Narator, VO Karakter, BGM & SFX
```

---

## Urutan Kerja Produksi (Agar Bebas Glitch)

1. **Langkah 1 — Buat Master Reference Image (Wajib Sebelum Generate Video):**
   Buka `docs/02-kunci-karakter-dan-vo.md`, generate **Turnaround Sheet** tiap karakter utama & gambar kunci lokasi kampus, lalu simpan ke `assets/characters/` dan `assets/locations/`.
2. **Langkah 2 — Generate First-Frame & Video (I2V Workflow):**
   Ikuti SOP di `docs/03-panduan-drama-china-dan-antiglitch.md`. Selalu gunakan metode **Image-to-Video (I2V)** dengan referensi wajah terkunci, bukan Text-to-Video mentah.
3. **Langkah 3 — Produksi Audio Terpisah (Narator vs Karakter):**
   Generate atau rekam audio `[VO: NARATOR]` memakai satu model suara khusus yang tidak dipakai karakter mana pun. Generate tiap `[VO: KARAKTER]` dengan profil suara yang sudah ditetapkan di `docs/02-kunci-karakter-dan-vo.md`.
4. **Langkah 4 — Editing & Subtitle C-Drama Style:**
   Pasang *badge* pengenalan nama + status karakter setiap karakter baru muncul, bedakan warna teks subtitel antara Narator dan Karakter, gunakan *sound effect* tajam (tamparan verbal, *whoosh*, detak jantung) dan potong tepat di detik *cliffhanger*.
5. **Langkah 5 — Kompilasi Per 10 Part:**
   Setiap selesai 1 Arc (10 Part = ±22 menit), gabungkan menjadi 1 video panjang `16:9` / `9:16` *"FULL ARC 1 (Part 1–10)"* untuk menaikkan jam tayang & pendapatan iklan YouTube.
