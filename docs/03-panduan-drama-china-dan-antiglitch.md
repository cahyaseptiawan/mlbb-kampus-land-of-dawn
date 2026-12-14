# Panduan Format Drama China Short YouTube & SOP Anti-Glitch AI

Dokumen ini memadukan **rumus retensi tinggi Drama Pendek China (Duanju / ReelShort / DramaBox / YouTube Shorts)** dengan **SOP teknis Anti-Glitch AI Video** agar hasil produksi dari Part 1 sampai Part 70 terasa seperti drama studio profesional — penonton **langsung paham alurnya** dan **tidak terganggu glitch visual atau suara tertukar**.

---

## 1. Rumus Struktur Drama China Short (Durasi 2:00 – 2:30)

Setiap 1 Part (2–2,5 menit) **BUKAN** potongan acak dari cerita panjang, melainkan **1 cerita mini utuh** yang mengikuti kurva ketegangan (*Tension Waveform*):

| Segmen | Waktu | Fungsi | Wajib Ada di Layar |
| :--- | :--- | :--- | :--- |
| **1. HOOK KERAS** | `0:00 – 0:08` | Mengunci penonton agar tidak *swipe* | Langsung masuk konflik, penghinaan, kejutan, atau aksi nyata. **Dilarang opening lambat / intro logo.** |
| **2. KONTEKS KILAT** | `0:08 – 0:40` | Membuat penonton **langsung paham** | Narator merangkum situasi/taruhan dengan 1–2 kalimat tajam + *badge* nama & status karakter muncul di layar. |
| **3. ESKALASI KONFLIK** | `0:40 – 1:35` | Memancing emosi (marah/kasihan/penasaran) | Pihak kuat menekan pihak lemah; dialog eksplisit, pendek, menusuk, minim basa-basi. |
| **4. THE TURN (PEMBALIKAN)** | `1:35 – 2:05` | "Tamparan Balik" (*Face-Slap*) atau Fakta Baru | Ada 1 perubahan arah: bantuan tak terduga, bukti baru muncul, atau karakter utama melawan balik dengan cerdas. |
| **5. CLIFFHANGER** | `2:05 – 2:30` | Memaksa penonton klik Part berikutnya | Potong tepat di puncak pengungkapan, ancaman baru, atau tatapan syok (*freeze/cut to black* + SFX dentuman). |

### Prinsip "Penonton Harus Langsung Paham" (Clarity Rules)
1. **Badge Pengenalan Karakter (Lower-Third):**
   Setiap kali karakter muncul pertama kali di sebuah Arc (atau di Part 1–10), tampilkan kotak teks kecil di kiri bawah selama 2,5 detik:
   - `LESLEY VANCE — Mahasiswi Beasiswa Penuh`
   - `GUSION PAXLEY — Putra Pewaris Yayasan Kampus`
   - `AAMON PAXLEY — Ketua Yayasan (Kakak Gusion)`
2. **Dialog Eksplisit, Tanpa Teka-Teki Membingungkan:**
   Di layar HP, penonton sering menonton sambil melakukan hal lain. Pastikan motif karakter diucapkan dengan jelas (bukan simbolisme yang terlalu rumit).
3. **Narator Sebagai "Jembatan Pemahaman":**
   Gunakan `[VO: NARATOR]` untuk:
   - Menjelaskan latar waktu/tempat secara cepat (*"30 menit sebelumnya..."*, *"Tanpa mereka sadari..."*).
   - Mengingatkan taruhan (*"Jika beasiswa itu dicabut, Lesley dan adiknya akan kehilangan satu-satunya masa depan mereka."*).
   - Menutup *cliffhanger* agar penonton tahu apa yang dipertaruhkan di Part selanjutnya.
4. **Dominasi Framing Close-Up (9:16):**
   Minimal **70% shot adalah Close-Up (CU) atau Medium Close-Up (MCU)** pada wajah & mata. Hindari *wide shot* terlalu lama karena ekspresi karakter tidak terlihat di layar ponsel.

---

## 2. SOP Teknis Anti-Glitch (Wajib Diterapkan Saat Generate AI)

Glitch paling umum di video drama AI adalah: **wajah berubah antar adegan (*face drift*), baju tiba-tiba ganti warna, jari berlebih, mulut bergerak aneh saat diam, dan latar belakang meleleh (*morphing*).**

Ikuti **6 Aturan Wajib** berikut untuk menghapus glitch:

### Aturan 1: Wajib Alur I2V (Image-to-Video), BUKAN T2V Mentah
1. Generate dulu **Gambar Awal (Keyframe / First Frame)** menggunakan Master Reference Image (`assets/characters/CHAR_..._REF.png`) + Lokasi Reference (`assets/locations/LOC_...png`) pada model gambar yang mendukung *Character/Subject Reference* (mis. Nano Banana / Flux Kontext / Midjourney `--cref`).
2. Periksa gambar terlebih dahulu: pastikan **penutup mata Lesley ada di mata kanan**, **pin pedang Aamon ada di kerah kiri**, **jumlah jari normal (5 jari)**, dan **ekspresi pas**. Jika cacat, *regenerate gambarnya dulu* (jauh lebih murah & cepat daripada memperbaiki video rusak!).
3. Baru ubah gambar bersih tersebut menjadi video **3–5 detik per klip** menggunakan **Image-to-Video (I2V)** (mis. Kling, Veo, Runway, Hailuo/Minimax).

### Aturan 2: Satu Klip = Satu Gerakan Sederhana (3–5 Detik)
Jangan menyuruh AI melakukan 3 aksi sekaligus dalam 1 klip 10 detik (pasti glitch!).
- **SALAH:** *"Lesley berlari, menabrak Gusion, kameranya jatuh, lalu mereka berdebat sambil berjalan ke aula."* → **PASTI GLITCH.**
- **BENAR (Pecah jadi 3 klip pendek):**
  - Klip A (3 dtk): Lesley berjalan cepat di koridor sambil memeluk map.
  - Klip B (3 dtk): Kamera DSLR jatuh mengenai lantai marmer (*insert shot*, tanpa wajah!).
  - Klip C (4 dtk): Close-up wajah Gusion menunduk melihat noda kopi di bajunya, lalu perlahan mengangkat mata menatap dingin.

### Aturan 3: Gunakan Prompt Gerakan Kronologis (*Chronological Action*)
Selalu tulis aksi dengan urutan waktu yang jelas:
- `Begins by [posisi awal], then slowly [gerakan utama], finally [ekspresi akhir].`
- Contoh: `Begins looking down at the spilled coffee on his chest, then slowly lifts his head, narrows his ice-blue eyes, and speaks coldly.`

### Aturan 4: Kunci Pergerakan Kamera (Controlled Camera Only)
Di rasio vertikal `9:16`, kamera yang berputar liar merusak struktur wajah AI. Gunakan **HANYA** 5 gerakan kamera aman ini:
1. `Static medium close-up` (kamera diam, paling aman dari glitch)
2. `Slow smooth push-in` (maju pelan ke wajah untuk efek dramatis)
3. `Subtle pull-back` (mundur pelan untuk memperlihatkan lawan bicara)
4. `Over-the-shoulder static shot` (untuk dialog dua orang agar tidak ada dua wajah saling *morphing* di satu frame!)
5. `Insert close-up` (fokus ke benda: kamera jatuh, pin perak, layar HP, tangan memegang map — efektif menyembunyikan transisi dan menaikkan tensi!)

### Aturan 5: Hindari 2 Wajah Berdekatan Berbicara Bersamaan
AI video sering mencampur wajah (*face swap glitch*) jika 2 karakter bicara berdekatan dalam 1 frame.
- Solusi: Gunakan teknik **Shot / Reverse-Shot** (Klip A: Close-up Lesley bicara → Klip B: Close-up Gusion membalas → Klip C: *Over-the-shoulder* dari belakang bahu Lesley menghadap Gusion). Teknik ini juga persis seperti kamera sinetron/C-Drama asli!

### Aturan 6: Blok Anti-Glitch Wajib (*Negative Constraints*)
Selalu sertakan di setiap prompt video & negative prompt:
```text
NEGATIVE / ANTI-GLITCH LOCK:
no face morphing, no identity drift, no sudden wardrobe or color change, no eyepatch switching sides, no extra fingers or distorted hands, no melting background, no flickering lighting, no unnatural rapid mouth flapping, stable facial geometry, crisp focus, continuous temporal coherence.
```

---

## 3. Aturan Lip-Sync & Pemisahan Audio (Agar Tidak Glitch Suara)

1. **Saat `[VO: NARATOR]` berbicara:**
   - **MULUT KARAKTER HARUS TERTUTUP (`mouth closed, listening / walking / thinking`).** Jangan pakai klip mulut bergerak saat narator bicara, karena penonton akan bingung apakah itu suara karakter atau narator!
2. **Saat `[VO: KARAKTER (BATIN)]` (suara hati):**
   - Mulut karakter tetap tertutup, ekspresi mata bergerak cemas/tegas, tambah *reverb tipis* pada audio.
3. **Saat `[VO: KARAKTER]` berdialog:**
   - Gunakan *lip-sync* khusus (atau klip berbicara natural yang disinkronkan panjang klipnya tepat dengan durasi audio dialog).
   - Jangan biarkan audio dua karakter bertabrakan tanpa jeda kecuali memang ditulis `[MEMOTONG]`.

---

## 4. Checklist Quality Control (QC) Sebelum Upload YouTube Shorts

Centang semua poin ini sebelum merender final setiap Part:
- [ ] Durasi total di antara **2:00 – 2:30** (aman di bawah 3 menit & retensi padat).
- [ ] **0:00–0:08** langsung konflik / hook kuat (tidak ada intro kosong).
- [ ] Penutup mata Lesley konsisten di **mata kanan** di semua klip (jangan ter-mirror saat edit!).
- [ ] Pin perak Aamon konsisten di **kerah kiri**.
- [ ] Tidak ada glitch jari, wajah meleleh, atau teks acak dari AI di background.
- [ ] Suara `[VO: NARATOR]` benar-benar berbeda dari suara semua karakter.
- [ ] Subtitel Narator (**Kuning Emas**) jelas berbeda dari Subtitel Karakter (**Putih + Label Nama**).
- [ ] Musik latar (BGM) 100% bebas hak cipta (*royalty-free* / *YouTube Audio Library*) — wajib karena Shorts > 1 menit rawan blokir Content ID.
- [ ] Bagian akhir terpotong tepat di **Cliffhanger** + teks `"Bersambung ke Part X..."`.
