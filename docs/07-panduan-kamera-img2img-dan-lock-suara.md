# Panduan Sudut Kamera (9:16), Foto-to-Image (Img2Img) & Kunci Suara Permanen (Part 1–70)

Dokumen ini adalah panduan teknis wajib agar **pengambilan gambar (Foto-to-Image & sudut kamera)** dan **suara setiap karakter** tetap **100% identik, sinematik, dan bebas glitch** dari Part 1 sampai Part 70.

---

## 1. Formula Prompt Foto-to-Image (Reference-to-Image / Img2Img)

Jangan pernah membuat gambar adegan hanya dari teks kosong. Selalu masukkan **Foto Master Karakter** (`assets/characters/CHAR_*_REF.png`) + **Foto Lokasi** (`assets/locations/LOC_*.png`) ke dalam generator gambar yang mendukung *Image Reference / Multi-Reference* (Nano Banana / Gemini, Flux Kontext, Midjourney `--cref`, Kling Elements, atau Whisk).

### Rumus Baku Prompt Foto-to-Image:
```text
[1. PENGIKAT FOTO REFERENSI] + [2. SUDUT KAMERA & LENSA (9:16)] + [3. EKSPRESI & POSE SPESIFIK] + [4. PENGIKAT LOKASI & CAHAYA] + [5. KUNCI ANTI-GLITCH]
```

### Contoh Siap Pakai (Single Character — 1 Karakter):
* **Input Gambar 1:** `CHAR_LESLEY_REF.png`
* **Input Gambar 2:** `LOC_KORIDOR_KAMPUS.png`
* **Prompt:**
```text
Using the exact same woman from Image 1 (Lesley, preserving her exact facial structure, long wavy crimson-red hair, slender black eyepatch strictly over her RIGHT eye, sharp amber-brown left eye, white collared shirt, light beige knitted vest, and vintage black DSLR camera around her neck), placed inside the exact prestigious university marble corridor from Image 2.
Camera angle: Eye-level Medium Close-Up (MCU), 50mm cinematic lens, vertical 9:16 framing.
Expression & Pose: glaring forward fiercely with firm defiant eyes, mouth slightly parted mid-speech, left hand gripping her camera strap steadily (anatomically accurate five fingers).
Lighting: crisp morning sunlight from the tall windows in Image 2 with soft rim light on hair, shallow depth of field softly blurring the background.
Consistency Lock: 100% photorealistic live-action Chinese campus drama film still, shot on ARRI Alexa 35mm cinema camera, real human skin texture, strictly identical actor face and outfit to Image 1, eyepatch stays strictly on right eye, NOT anime, NOT 3D render, NOT CGI, no face drift, no wardrobe change, no extra fingers, no text, no watermark.
```

### Contoh Siap Pakai (Dialog 2 Orang — Teknik Anti-Glitch *Over-the-Shoulder*):
> **Kenapa tidak menampilkan 2 wajah menghadap depan bersamaan?** AI sering mengalami *face swap / morphing* jika dua wajah berdekatan. Gunakan teknik **Shot / Reverse-Shot** ala sinetron & drama China asli!

* **Input Gambar 1:** `CHAR_GUSION_REF.png`
* **Input Gambar 2:** `LOC_KORIDOR_KAMPUS.png`
* **Prompt:**
```text
Over-the-shoulder shot from behind the blurred dark-crimson hair and beige-vest shoulder of a female student in the left foreground, focusing sharply on the exact same young man from Image 1 (Gusion, preserving his exact face, sharp spiky dark-brown hair, piercing ice-blue eyes, silver stud earring on left ear, dark navy gold-trimmed blazer jacket over black t-shirt) standing inside the exact university corridor from Image 2.
Camera angle: Slight low-angle Medium Close-Up, 85mm lens, shallow depth of field, vertical 9:16 framing.
Expression: cold arrogant gaze directed toward the foreground shoulder, subtle smirk, mouth closed listening.
Consistency Lock: strictly identical face and blazer from Image 1, zero face morphing, zero background warping, crisp 4K detail.
```

### Pengaturan Penting Per Platform Img2Img:
| Platform | Parameter Pengunci Karakter | Catatan Anti-Glitch |
| :--- | :--- | :--- |
| **Midjourney** | `--cref [URL_CHAR_REF] --cw 100 --ar 9:16` | Pakai `--cw 100` (wajah + baju terkunci). Turunkan ke `--cw 80` hanya saat adegan ganti baju khusus (mis. Gaun Gala di Arc 2). |
| **Nano Banana / Gemini / Flux Kontext** | Upload `CHAR_*_REF.png` + `LOC_*.png`, awali prompt dengan *"Using the exact same person from Image 1..."* | Sebutkan ulang detail wajib (mis. *"eyepatch strictly on right eye"*, *"silver sword lapel pin on left collar"*). |
| **Kling AI (Elements / Omni Ref)** | Simpan `CHAR_*_REF.png` sebagai **Element Permanen** (`@Lesley`, `@Gusion`, dst.) | Cukup buat Element 1 kali untuk seluruh 70 Part! |

---

## 2. Kamus Sudut Kamera Wajib (Drama China Vertikal `9:16`)

Gunakan variasi sudut kamera ini agar video 2–2,5 menit terasa dinamis, emosional, dan nyaman ditonton di layar HP:

| Nama Sudut Kamera | Kata Kunci Prompt (Inggris) | Kapan Dipakai? | Porsi di 1 Part |
| :--- | :--- | :--- | :--- |
| **Medium Close-Up (MCU)** | `Eye-level medium close-up from chest up, 50mm lens` | **Shot Utama!** Dialog, debat, konfrontasi, reaksi | ~50% |
| **Tight Close-Up (CU)** | `Tight close-up portrait, eye-level, 85mm shallow depth of field` | Kalimat tamparan balik, ancaman Alice, pengakuan cinta, air mata | ~20% |
| **Over-the-Shoulder (OTS)** | `Over-the-shoulder shot past blurred foreground shoulder, 85mm lens` | Adu mulut 2 tokoh (Lesley vs Gusion / Aamon / Alice) | ~10% |
| **Insert / Detail Shot** | `Extreme close-up insert shot on object, sharp focus, no face` | Kamera jatuh, Pin Pedang Perak, layar HP, layar CCTV merah, amplop 150 juta | ~10% |
| **Low-Angle (Sudut Bawah)** | `Subtle low-angle medium close-up looking slightly upward` | Menunjukkan dominasi/karisma (Aamon di podium, Gusion membela Lesley, Chou siap duel) | ~5% |
| **High-Angle (Sudut Atas)** | `Subtle high-angle medium shot looking slightly downward` | Menunjukkan karakter terpojok/kasihan (Lesley dipermalukan di aula, Harley pucat) | ~3% |
| **Dutch Angle (Miring 5°)** | `Subtle 5-degree Dutch tilt close-up` | Momen syok berat, jebakan gudang, perampokan di parkiran gelap | ~2% |

> **Pantangan Kamera Vertikal `9:16`:**
> - **Hindari *Extreme Wide Shot* terlalu lama** (wajah terlalu kecil di HP & AI mudah membuat wajah jauh jadi meleleh/glitch).
> - **Hindari gerakan `360 orbit`, `fast pan`, atau `whip pan`** di I2V karena hampir pasti merusak proporsi wajah & penutup mata.

---

## 3. Sistem Kunci Suara Permanen (Voice Lock — Anti Berubah Part 1–70)

Agar suara **Pembaca Narasi** dan **setiap karakter** tidak pernah berubah nada, timbre, atau tertukar dari Part 1 sampai Part 70, terapkan **4 Aturan Wajib Voice Lock**:

### Aturan 1: 1 Karakter = 1 `voice_id` Permanen (Jangan Pernah Ganti Model)
Semua konfigurasi suara dikunci di file **`assets/audio/voice_lock_config.json`**.
- Saat kamu memilih suara di **ElevenLabs / Fish Audio / Gemini TTS**, langsung catat `voice_id`, `model`, `stability`, `similarity_boost`, `style`, dan `speed` ke file JSON tersebut.
- **Dilarang keras** mengganti `voice_id` atau memakai suara yang sama untuk dua karakter berbeda (termasuk antara **Narator** dan **Gusion/Aamon**!).

### Aturan 2: Buat "Golden Audio Sample" (10 Detik) di Part 1
Saat selesai men-generate suara terbaik untuk setiap tokoh di **Part 1**, simpan 1 potongan kalimat jernih berdurasi 5–10 detik ke `assets/audio/voice_samples/`:
- `SAMPLE_NARATOR.wav`
- `SAMPLE_LESLEY.wav`
- `SAMPLE_GUSION.wav`
- `SAMPLE_CHOU.wav`
- `SAMPLE_AAMON.wav`
- `SAMPLE_ALICE.wav`
- `SAMPLE_ALUCARD.wav`
- `SAMPLE_MIYA.wav`
- `SAMPLE_TIGREAL.wav`
- `SAMPLE_HARLEY.wav`

**Manfaatnya:**
1. Jika pakai **Fish Audio / Voice Cloning / Reference-Audio TTS**, selalu unggah file `SAMPLE_*.wav` yang sama persis sebagai referensi di setiap Part → suara dijamin 100% identik sampai Part 70!
2. Jika pakai **ElevenLabs / Gemini TTS**, dengarkan 3 detik `SAMPLE_*.wav` sebelum *export* Part baru untuk memastikan tidak ada pergeseran *pitch* atau kecepatan.

### Aturan 3: Mengubah Emosi Tanpa Mengubah Karakter Suara
Ketika karakter sedang marah, menangis, atau berbisik:
- **TETAP pakai `voice_id` yang sama!**
- Ubah hanya **gaya baca / tanda baca / prompt emosi** (misal tambah tanda seru, jeda `...`, atau geser slider *Style Exaggeration* maksimal ±15% saja).
- Jangan menurunkan *Stability* di bawah `0.35` (di ElevenLabs), karena di bawah 0.35 warna suara AI mulai berubah menjadi seperti orang lain.

### Aturan 4: Preset Mixing Tetap di CapCut / Editor Audio
| Jenis Audio | Volume Target | Efek Wajib | Aturan Visual |
| :--- | :--- | :--- | :--- |
| **`[VO: NARATOR]`** | `-12 dB` hingga `-14 dB` | EQ hangat (+2 dB bass 120 Hz), **tanpa reverb** | Mulut karakter di layar **WAJIB TERTUTUP** |
| **`[VO: KARAKTER]` (Dialog)** | `-12 dB` hingga `-14 dB` | Bersih (*dry vocal*), *noise reduction ON* | Pakai **Lip-Sync** sesuai panjang audio |
| **`[VO: KARAKTER (BATIN)]`** | `-14 dB` | **Voice ID karakter tetap sama** + tambah **Light Reverb 18%** | Mulut karakter **TERTUTUP**, ekspresi mata berpikir/tegang |
| **BGM (Musik Latar)** | `-24 dB` (saat ada VO), naik ke `-16 dB` saat jeda aksi | *Auto-ducking* tiap VO masuk | Wajib 100% *Royalty-Free* |
