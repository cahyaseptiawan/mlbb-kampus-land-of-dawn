# Di Balik Gerbang Universitas Land of Dawn — Series 70 Part (YouTube Shorts)

Repositori produksi resmi untuk serial drama pendek vertikal (`9:16`) bertema **Drama Kampus Mobile Legends: Bang Bang (Modern AU)** berdurasi **2 – 2,5 menit per part**, dirancang dengan struktur ritme **Drama Pendek China (Duanju / Micro-Drama)** dan sistem **Kunci Karakter + Anti-Glitch AI** agar konsisten dari **Part 1 hingga Part 70**.

---

## Spesifikasi Produksi
- **Total Episode:** 70 Part (dibagi ke dalam **7 Arc × 10 Part**)
- **Durasi per Part:** `2:00 – 2:30` (aman masuk YouTube Shorts batas 3 menit & bisa digabung jadi video kompilasi panjang per Arc)
- **Rasio Video:** Vertikal `9:16` (`1080 × 1920`, 24/30 fps)
- **Gaya Visual:** Semi-Realistik Anime / 3D Cinematic High-Budget Drama (konsisten dengan identitas karakter Mobile Legends versi kampus modern)
- **Sistem Suara (VO):** **1 VO Narator Khusus** + **VO Karakter Unik Berbeda-beda** untuk setiap hero (tidak pernah tercampur)

---

## Struktur Repositori

```text
mlbb-kampus-land-of-dawn/
├── README.md                                   # Ringkasan & alur kerja produksi
├── docs/
│   ├── 01-master-roadmap-70-part.md            # Peta besar 70 Part (7 Arc × 10 Part) + benang merah misteri
│   ├── 02-kunci-karakter-dan-vo.md             # Kunci Karakter (Visual Lock, Turnaround Prompt, Lokasi Lock) & VO Casting
│   ├── 03-panduan-drama-china-dan-antiglitch.md# Formula Drama China Short YouTube + SOP Anti-Glitch AI & Subtitle
│   └── 04-arc-1-outline-part-1-10.md           # Rincian plot Part 1–10 (Hook, Eskalasi, Turn, Cliffhanger)
├── scripts/
│   ├── TEMPLATE-PART.md                        # Template naskah standar untuk Part 4–70
│   └── arc-01/
│       ├── part-01.md                          # Naskah Produksi Lengkap Part 1 (2:20)
│       ├── part-02.md                          # Naskah Produksi Lengkap Part 2 (2:25)
│       └── part-03.md                          # Naskah Produksi Lengkap Part 3 (2:25)
└── assets/
    ├── characters/                             # Simpan Master Reference Image (Turnaround Sheet) karakter
    ├── locations/                              # Simpan Master Reference Image lokasi kampus
    └── audio/                                  # Simpan hasil rekaman/TTS VO Narator, VO Karakter, BGM & SFX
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
