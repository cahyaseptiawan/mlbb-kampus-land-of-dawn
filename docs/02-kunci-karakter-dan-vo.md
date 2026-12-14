# Kunci Karakter (Character Lock), Lokasi Lock & Sistem VO Terpisah

> **ATURAN MUTLAK ANTI-GLITCH:**
> 1. **JANGAN PERNAH memparafrasekan** teks di dalam kotak `VISUAL ANCHOR` saat membuat prompt gambar/video. Salin persis kata demi kata dari Part 1 sampai Part 70 agar AI tidak mengganti wajah, gaya rambut, atau pakaian karakter.
> 2. **WAJIB gunakan suara (VO) yang berbeda** antara `[VO: NARATOR]` dan setiap `[VO: KARAKTER]`. Narator TIDAK BOLEH terdengar seperti salah satu tokoh.

---

## 1. Sistem Voice-Over (VO) Terpisah

Agar penonton langsung paham mana yang **Narasi (Pencerita)** dan mana yang **Dialog Karakter** (bahkan ketika menonton sambil sibuk), gunakan pemisahan suara dan warna subtitel berikut:

| Tag Naskah | Peran | Profil Suara (VO Casting) | Tempo & Gaya | Warna Subtitel |
| :--- | :--- | :--- | :--- | :--- |
| `[VO: NARATOR]` | Pembaca Narasi / Pencerita | Pria dewasa (28–35 thn), suara bariton hangat-dramatis ala pencerita *C-Drama / Storytelling YouTube*, artikulasi sangat jelas, *non-acting* (netral tapi menegangkan) | Sedang (1.0x), jeda dramatis 0.4 detik sebelum *plot twist* | **Kuning Emas** (`#FFD54F`) + *outline* hitam |
| `[VO: LESLEY]` | Protagonis Wanita | Wanita muda (19–21 thn), alto jernih, tegas, tidak manja, bergetar emosional saat sedih tapi tajam saat marah | Normal (1.0x), penekanan kuat di kata kunci | **Putih** (`#FFFFFF`) + aksen *badge* merah muda |
| `[VO: GUSION]` | Protagonis Pria | Pria muda (20–22 thn), tenor-bariton agak rendah, nada dingin/sarkastik di awal, melembut saat peduli | Sedikit santai (0.95x), datar-dingin di Arc 1 | **Putih** (`#FFFFFF`) + aksen *badge* biru elektrik |
| `[VO: CHOU]` | Sahabat / Komedi & Aksi | Pria muda (19–21 thn), suara cerah, energik, santai, logat anak muda kampus yang luwes | Agak cepat (1.08x), ekspresif & penuh semangat | **Putih** (`#FFFFFF`) + aksen *badge* oranye |
| `[VO: HARLEY]` | Adik Lesley | Remaja laki-laki (15–16 thn), suara ceria, pintar, agak jahil tapi sayang kakak | Cepat-ceria (1.1x) | **Putih** (`#FFFFFF`) + aksen *badge* ungu muda |
| `[VO: AAMON]` | Ketua Yayasan | Pria dewasa muda (25–27 thn), bariton berat, berwibawa, tenang, dingin, tanpa emosi berlebih | Pelan-terukur (0.90x), aura bos besar | **Putih** (`#FFFFFF`) + aksen *badge* biru tua |
| `[VO: ALICE]` | Wakil Rektor (Antagonis) | Wanita dewasa (32–38 thn), suara lembut-manis tapi penuh sindiran (*passive-aggressive*), licik saat sendirian | Pelan-mengalun (0.92x), sering tersenyum saat bicara | **Putih** (`#FFFFFF`) + aksen *badge* merah marun |
| `[VO: ALUCARD]` | Ketua Pers Kampus | Pria muda (21–23 thn), suara mantap, serius, sedikit serak keren, penuh keyakinan | Stabil (0.98x) | **Putih** (`#FFFFFF`) + aksen *badge* biru baja |
| `[VO: MIYA]` | Ketua BEM | Wanita muda (21–22 thn), suara tegas, teratur, ramah namun berwibawa seperti pemimpin organisasi | Stabil (1.0x) | **Putih** (`#FFFFFF`) + aksen *badge* perak-biru |
| `[VO: TIGREAL]` | Dosen Disiplin | Pria paruh baya (40–45 thn), suara bass lantang, tegas, disiplin, penuh wibawa | Tegas-bertenaga (0.95x) | **Putih** (`#FFFFFF`) + aksen *badge* emas tua |
| `[VO: GUINEVERE]` | Tunangan Gusion (Arc 2+) | Wanita muda (19–21 thn), suara tinggi-elegan, agak angkuh di awal, rapuh & tulus di Arc 6 | Elegan-tajam (1.0x) | **Putih** (`#FFFFFF`) + aksen *badge* pink-emas |
| `[VO: DYRROTH]` | Ketua Geng Kampus (Arc 3+) | Pria muda (19–20 thn), suara serak-agresif, meledak-ledak, memberontak | Cepat-keras (1.05x) | **Putih** (`#FFFFFF`) + aksen *badge* merah menyala |
| `[VO: SILVANNA]` | Sekretaris BEM (Arc 3+) | Wanita muda (21–22 thn), suara lembut tapi kuat, penuh tekad & keibuan pada adiknya | Tenang-tegas (0.98x) | **Putih** (`#FFFFFF`) + aksen *badge* putih-emas |

> **Aturan Mixing Audio (Penting agar Penonton Paham):**
> - Saat `[VO: NARATOR]` berbicara, turunkan BGM ke **-22 dB** dan beri jeda **0.3 detik** sebelum berpindah ke `[VO: KARAKTER]`.
> - Saat `[VO: LESLEY (BATIN)]` (monolog dalam hati), tambahkan efek audio *light reverb / echo tipis* agar penonton langsung tahu itu suara hati, bukan ucapan lantang dan bukan Narator!

---

## 2. Gaya Visual Global (Global Style Lock)

Tempelkan blok gaya ini di setiap prompt gambar/video agar estetika dari Part 1 sampai Part 70 terasa seperti satu studio produksi:

```text
GLOBAL STYLE LOCK (LIVE-ACTION C-DRAMA):
100% photorealistic live-action Chinese/East Asian university television drama cinematography, real human actors and actresses, natural human skin texture with realistic pores, real fabric and hair physics, shot on ARRI Alexa 35mm cinema camera, natural cinematic campus lighting, shallow depth of field, vertical 9:16 framing, NOT anime, NOT 3D render, NOT CGI, NOT cartoon, zero morphing.
```

---

## 3. Kunci Karakter Inti (Visual Anchor & Turnaround Master Prompts)

### A. LESLEY VANCE *(Protagonis — Mahasiswi Beasiswa)*
- **Kode Aset:** `CHAR_LESLEY_REF.png`
- **Ciri Wajib:** Rambut merah marun panjang bergelombang diikat sebagian/tergerai rapi, **penutup mata hitam bergaya medis/modern di mata kanan** (atau versi opsional: bekas luka tipis di dekat mata kanan jika tidak pakai *eyepatch* — **DIKUNCI: memakai penutup mata hitam ramping modern di mata kanan** agar langsung dikenali fans Mobile Legends!), mata kiri coklat keemasan tajam, kalung tali kamera DSLR vintage tua di leher.
- **Visual Anchor (Salin Persis):**
  ```text
  Lesley, 19-year-old East Asian female university freshman with long wavy crimson-red hair, slender black modern eyepatch over her right eye, sharp amber-brown left eye, fair skin, wearing a neat white collared shirt under a light beige knitted vest, dark navy pleated knee-length skirt, worn brown crossbody messenger bag, and a vintage black DSLR camera hanging around her neck
  ```
- **Prompt Generate Master Reference (Turnaround Sheet — Buat Pertama Kali):**
  ```text
  Character design turnaround sheet of Lesley, 19-year-old East Asian female university freshman with long wavy crimson-red hair, slender black modern eyepatch over her right eye, sharp amber-brown left eye, fair skin, wearing a neat white collared shirt under a light beige knitted vest, dark navy pleated knee-length skirt, brown leather sneakers, and a vintage black DSLR camera around her neck. Three full-body views: front view, side profile view, and three-quarter view. Neutral studio grey background, even soft lighting, consistent facial features, 100% photorealistic live-action Chinese campus TV drama film still, real human photography shot on ARRI Alexa 35mm cinema camera, NOT anime, NOT 3D render, NOT CGI, ultra-sharp 4K reference sheet, no text, no watermark.
  ```

---

### B. GUSION PAXLEY *(Protagonis — Putra Konglomerat Paxley)*
- **Kode Aset:** `CHAR_GUSION_REF.png`
- **Ciri Wajib:** Rambut coklat tua runcing rapi (*messy-sharp spiky undercut* ala Gusion modern), mata biru es tajam dan dingin, anting stud perak kecil di telinga kiri, jaket universitas mewah biru tua-emas dengan kerah tinggi di atas kaos hitam polos, jam tangan mewah perak.
- **Visual Anchor (Salin Persis):**
  ```text
  Gusion, 20-year-old handsome East Asian male university student with sharp spiky dark-brown hair, piercing ice-blue eyes, sharp jawline, small silver stud earring on left ear, wearing a tailored dark navy and gold-trimmed luxury university blazer jacket over a fitted black t-shirt, slim black trousers, and a sleek silver wristwatch
  ```
- **Prompt Generate Master Reference (Turnaround Sheet):**
  ```text
  Character design turnaround sheet of Gusion, 20-year-old handsome East Asian male university student with sharp spiky dark-brown hair, piercing ice-blue eyes, sharp jawline, small silver stud earring on left ear, wearing a tailored dark navy and gold-trimmed luxury university blazer jacket over a fitted black t-shirt, slim black trousers, black leather shoes, and a sleek silver wristwatch. Three full-body views: front view, side profile view, and three-quarter view. Neutral studio grey background, even soft lighting, consistent facial features, 100% photorealistic live-action Chinese campus TV drama film still, real human photography shot on ARRI Alexa 35mm cinema camera, NOT anime, NOT 3D render, NOT CGI, ultra-sharp 4K reference sheet, no text, no watermark.
  ```

---

### C. CHOU *(Sahabat Lesley — Anak Beasiswa Jurusan Olahraga)*
- **Kode Aset:** `CHAR_CHOU_REF.png`
- **Ciri Wajib:** Rambut hitam cepak-runcing energik, mata coklat cerah penuh semangat, plester kecil di pangkal hidung atau pipi kiri, jaket track olahraga kuning-hitam terbuka di atas kaos putih, celana training hitam.
- **Visual Anchor (Salin Persis):**
  ```text
  Chou, 20-year-old athletic East Asian male university student with short spiky jet-black hair, bright energetic dark-brown eyes, friendly confident grin, wearing an unzipped yellow-and-black sports track jacket over a white crewneck t-shirt, black athletic joggers, and white sneakers
  ```
- **Prompt Generate Master Reference (Turnaround Sheet):**
  ```text
  Character design turnaround sheet of Chou, 20-year-old athletic East Asian male university student with short spiky jet-black hair, bright energetic dark-brown eyes, friendly confident expression, wearing an unzipped yellow-and-black sports track jacket over a white crewneck t-shirt, black athletic joggers, and white sneakers. Three full-body views: front view, side profile view, and three-quarter view. Neutral studio grey background, even soft lighting, 100% photorealistic live-action Chinese campus TV drama film still, real human photography shot on ARRI Alexa 35mm cinema camera, NOT anime, NOT 3D render, NOT CGI, ultra-sharp 4K reference sheet, no text, no watermark.
  ```

---

### D. AAMON PAXLEY *(Ketua Yayasan — Kakak Gusion)*
- **Kode Aset:** `CHAR_AAMON_REF.png`
- **Ciri Wajib:** Rambut coklat-abu gelap disisir rapi ke belakang dengan beberapa helai jatuh di dahi, mata biru gelap dingin berwibawa, setelan jas tiga lapis biru midnight mewah, **PIN PERAK BERBENTUK PEDANG** di kerah kiri jas (benda kunci cerita!).
- **Visual Anchor (Salin Persis):**
  ```text
  Aamon, 26-year-old tall aristocratic East Asian male chairman with neatly swept-back dark ash-brown hair and sharp cold steel-blue eyes, stoic expression, wearing a bespoke midnight-blue three-piece business suit, crisp white dress shirt, dark silk tie, and a distinctive gleaming silver sword-shaped lapel pin on his left collar
  ```
- **Prompt Generate Master Reference (Turnaround Sheet):**
  ```text
  Character design turnaround sheet of Aamon, 26-year-old tall aristocratic East Asian male chairman with neatly swept-back dark ash-brown hair and sharp cold steel-blue eyes, stoic expression, wearing a bespoke midnight-blue three-piece business suit, crisp white dress shirt, dark silk tie, black dress shoes, and a distinctive gleaming silver sword-shaped lapel pin on his left collar. Three full-body views: front view, side profile view, and three-quarter view. Neutral studio grey background, even soft lighting, 100% photorealistic live-action Chinese campus TV drama film still, real human photography shot on ARRI Alexa 35mm cinema camera, NOT anime, NOT 3D render, NOT CGI, ultra-sharp 4K reference sheet, no text, no watermark.
  ```

---

### E. ALICE *(Wakil Rektor — Antagonis Utama)*
- **Kode Aset:** `CHAR_ALICE_REF.png`
- **Ciri Wajib:** Rambut hitam panjang bergelombang rapi disanggul rendah/tergerai elegan, mata merah marun gelap tajam, lipstik merah anggur, setelan blazer wanita merah marun-hitam mewah, anting mutiara gelap, senyum ramah yang terasa manipulatif.
- **Visual Anchor (Salin Persis):**
  ```text
  Alice, 35-year-old elegant East Asian female vice-chancellor with long glossy wavy black hair, piercing dark crimson eyes, burgundy lipstick, subtle manipulative smile, wearing a tailored crimson-and-black designer blazer suit, black silk blouse, and dark pearl drop earrings
  ```
- **Prompt Generate Master Reference (Turnaround Sheet):**
  ```text
  Character design turnaround sheet of Alice, 35-year-old elegant East Asian female vice-chancellor with long glossy wavy black hair, piercing dark crimson eyes, burgundy lipstick, subtle composed smile, wearing a tailored crimson-and-black designer blazer suit, black silk blouse, pencil skirt, black heels, and dark pearl drop earrings. Three full-body views: front view, side profile view, and three-quarter view. Neutral studio grey background, even soft lighting, 100% photorealistic live-action Chinese campus TV drama film still, real human photography shot on ARRI Alexa 35mm cinema camera, NOT anime, NOT 3D render, NOT CGI, ultra-sharp 4K reference sheet, no text, no watermark.
  ```

---

### F. HARLEY VANCE *(Adik Lesley)*
- **Kode Aset:** `CHAR_HARLEY_REF.png`
- **Ciri Wajib:** Rambut pirang kecoklatan agak acak manis, mata cerah penuh semangat, seragam SMA rapi dengan rompi biru tua & dasi merah, membawa tas ransel sekolah.
- **Visual Anchor (Salin Persis):**
  ```text
  Harley, 15-year-old cheerful East Asian teenage boy with tousled light-brown hair, bright expressive amber eyes, wearing a neat high-school white shirt with a dark blue sweater vest and red tie
  ```

### G. ALUCARD *(Senior — Ketua Pers Kampus)*
- **Kode Aset:** `CHAR_ALUCARD_REF.png`
- **Ciri Wajib:** Rambut pirang emas agak panjang menyentuh kerah, mata biru tajam penuh tekad, jaket kulit coklat tua di atas kemeja abu-abu terbuka, memakai kartu tanda pengenal `PRESS / PERS KAMPUS` di saku dada.
- **Visual Anchor (Salin Persis):**
  ```text
  Alucard, 22-year-old tall East Asian male senior student with layered golden-blonde hair reaching his collar, resolute blue eyes, wearing a fitted dark brown leather jacket over a charcoal henley shirt, dark jeans, and a campus press lanyard badge around his neck
  ```

### H. MIYA *(Senior — Ketua BEM)*
- **Kode Aset:** `CHAR_MIYA_REF.png`
- **Ciri Wajib:** Rambut perak-biru pucat panjang lurus terikat setengah dengan pita biru tua, mata biru jernih tenang, jas almamater BEM biru muda-putih dengan lencana emas ketua BEM.
- **Visual Anchor (Salin Persis):**
  ```text
  Miya, 21-year-old graceful East Asian female student council president with long straight pale silver-blue hair tied half-up with a dark ribbon, calm clear blue eyes, wearing a tailored light-blue and white student council blazer with a gold president badge
  ```

### I. PAK TIGREAL *(Dosen Disiplin & Kepala Kemahasiswaan)*
- **Kode Aset:** `CHAR_TIGREAL_REF.png`
- **Ciri Wajib:** Rambut coklat pendek rapi, janggut tipis rapi, bahu lebar tegap, kemeja putih lengan digulung + rompi tweed coklat tua dan dasi biru tua, tatapan tegas tapi adil.
- **Visual Anchor (Salin Persis):**
  ```text
  Tigreal, 43-year-old broad-shouldered authoritative male professor with neat short brown hair, neatly trimmed short beard, firm honest eyes, wearing a crisp white dress shirt, dark brown tweed vest, navy tie, and carrying a leather clipboard
  ```

### J. GUINEVERE BAROQUE *(Arc 2 — Tunangan Resmi Gusion)*
- **Kode Aset:** `CHAR_GUINEVERE_REF.png`
- **Ciri Wajib:** Rambut pirang kemerahan (*strawberry-blonde*) panjang bergelombang rapi, mata hijau zamrud tajam, blazer tweed mewah pink mawar beraksen emas di atas blus sutra putih, kalung mutiara elegan.
- **Visual Anchor (Salin Persis):**
  ```text
  Guinevere, 20-year-old aristocratic East Asian female university student with long voluminous wavy strawberry-blonde dyed hair, striking emerald-green eyes, elegant poised expression, wearing a luxury rose-pink and gold-trimmed designer tweed jacket over a white silk blouse, pleated cream skirt, and a delicate pearl necklace
  ```

### K. LANCELOT BAROQUE *(Arc 2 — Kakak Guinevere, Seleb Kampus Bangsawan)*
- **Kode Aset:** `CHAR_LANCELOT_REF.png`
- **Ciri Wajib:** Rambut pirang emas agak panjang bergelombang elegan diikat sebagian, wajah tampan aristokrat, kemeja sutra putih kerah terbuka sedikit di bawah jaket jas biru kerajaan berhias bros perak.
- **Visual Anchor (Salin Persis):**
  ```text
  Lancelot, 22-year-old flamboyant handsome aristocratic East Asian male senior student with shoulder-length wavy golden-blonde dyed hair styled half-up, charismatic sharp blue eyes, wearing a tailored royal-blue designer blazer over a crisp white silk collared shirt with a small silver lapel brooch
  ```

### L. ODETTE *(Arc 2 — Pacar Lancelot, Mahasiswi Seni Musik yang Ramah)*
- **Kode Aset:** `CHAR_ODETTE_REF.png`
- **Ciri Wajib:** Rambut coklat keemasan panjang lembut bergelombang dengan jepit mutiara putih di sisi kiri, mata biru lembut ramah, gaun kasual/cardigan putih-biru langit anggun.
- **Visual Anchor (Salin Persis):**
  ```text
  Odette, 21-year-old gentle graceful East Asian female music major with long flowing soft golden-brown hair pinned on one side with a white pearl hairpin, warm kind eyes, wearing an elegant soft sky-blue cashmere cardigan over a cream knee-length dress
  ```

---

## 4. Kunci Lokasi Kampus (Location Lock Prompts)

Generate 1 gambar referensi untuk tiap lokasi di `assets/locations/` agar latar belakang tidak berubah-ubah bentuk bangunannya:

1. **`LOC_GERBANG_KAMPUS.png` (Gerbang Universitas Land of Dawn):**
   ```text
   Grand modern-classical prestige university main gate with towering white marble pillars, ornate dark iron gates, a prominent gold crest reading "LAND OF DAWN UNIVERSITY", luxury black sedans passing by, manicured cherry-blossom lined walkway, bright crisp morning sunlight, vertical 9:16 cinematic background, 100% photorealistic live-action location photograph shot on ARRI Alexa 35mm cinema camera, NOT anime, NOT 3D render, NOT CGI, no people.
   ```
2. **`LOC_KORIDOR_KAMPUS.png` (Koridor Gedung Utama):**
   ```text
   Prestigious modern university indoor corridor with polished cream marble floors, tall floor-to-ceiling glass windows letting in warm morning sunlight, wooden bulletin boards and sleek blue-and-gold university banners hanging neatly, vertical 9:16 cinematic background, 100% photorealistic live-action location photograph shot on ARRI Alexa 35mm cinema camera, NOT anime, NOT 3D render, NOT CGI, no people.
   ```
3. **`LOC_AULA_BESAR.png` (Aula Besar Ospek & Sidang):**
   ```text
   Massive luxury university auditorium hall with tiered dark-red velvet seating, grand elevated wooden stage, huge central LED projection screen, ornate navy-and-gold "PAXLEY FOUNDATION" emblem above the stage, dramatic warm spotlighting, vertical 9:16 cinematic background, 100% photorealistic live-action location photograph shot on ARRI Alexa 35mm cinema camera, NOT anime, NOT 3D render, NOT CGI, no people.
   ```
4. **`LOC_RUANG_DISIPLIN.png` (Ruang Sidang Komite Beasiswa / Ruang Pak Tigreal):**
   ```text
   Formal university committee office room with dark walnut wood paneling, large conference desk covered with neatly stacked student files, tall arched window with venetian blinds casting dramatic daylight streaks, serious academic atmosphere, vertical 9:16 cinematic background, 100% photorealistic live-action location photograph shot on ARRI Alexa 35mm cinema camera, NOT anime, NOT 3D render, NOT CGI, no people.
   ```
5. **`LOC_RUANG_PERS.png` (Ruang UKM Pers Kampus Alucard):**
   ```text
   Cozy university student press club room filled with corkboards pinned with campus photos, computer monitors, stacked newspapers, camera equipment on shelves, warm afternoon light streaming through windows, vertical 9:16 cinematic background, 100% photorealistic live-action location photograph shot on ARRI Alexa 35mm cinema camera, NOT anime, NOT 3D render, NOT CGI, no people.
   ```
