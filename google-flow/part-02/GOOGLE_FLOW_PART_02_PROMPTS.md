# Paket Produksi Google Flow (Veo 3.1) — PART 02: "Dipermalukan di Depan 1.000 Orang! Gusion Malah Bantu?!"

> **Panduan Cepat Produksi Part 2 (Belajar dari Director's Cut Part 1 — Nol Glitch, Nol Putus Cerita!):**
> 1. **Langkah 0 (Wajib untuk 2 Karakter Baru):** Buat dulu 2 lembar referensi karakter baru di Gemini:
>    - `assets/characters/CHAR_TIGREAL_REF.png` + isolasi `ING_TIGREAL_FRONT.png`
>    - `assets/characters/CHAR_MIYA_REF.png` + isolasi `ING_MIYA_FRONT.png`
>    *(Lesley, Gusion, Chou, Alice, dan Aamon memakai referensi yang **100% sama** dari Part 1 di `assets/characters/`!)*
> 2. **Langkah 1 (18 Start Frame 9:16):** Generate 18 Start Frame ke folder `google-flow/part-02/frames/` (`S01_01` s/d `S04_04`). Setiap shot punya **sudut kamera berbeda** (tidak ada dua shot berurutan dengan angle identik!).
> 3. **Langkah 2 (Google Flow Veo 3.1 — `Portrait 9:16` · `Frames to Video`):** Unggah Start Frame dan *copy-paste* **`PROMPT VEO 3.1`** di bawah.
>    - **Anti-Filter Veo (PENTING!):** Untuk Shot 07 & Shot 09 (Chou), prompt Veo **sengaja tidak menyebut kata "Chou" + "yellow track jacket"** agar tidak memicu filter *prominent people* Veo 3.1!
>    - **Kunci Mulut Tertutup:** Pada Shot **03, 09, 10, 14, 15** (khusus VO Narator & Batin Lesley), prompt mengunci `mouth strictly closed` agar tidak ada gerak bibir bocor!
> 4. **Langkah 3 (Assembly Director's Cut):** Simpan hasil 18 klip `.mp4` ke `render/part-02/veo_clips/01..18_*.mp4` lalu jalankan `python tools/assemble_part02_directors_cut.py` untuk menggabungkan dengan **8 Suara Terkunci Permanen**, subtitel frasa dinamis, SFX, dan BGM sinematik (`1080×1920`, 30fps, ~`2:25`)!

---

## Ringkasan 18 Shot Linear & Variasi Sudut Kamera (Part 02 — Target `2:25`)

| No | File Start Frame (`frames/`) | Sudut Kamera (Angle Lock) | Pembicara VO | Mulut di Veo | Durasi Target |
| :---: | :--- | :--- | :--- | :---: | :---: |
| **01** | `S01_01_red_folder_drop.png` | Low-Angle Floor Insert | `[VO: SENIOR PANITIA]` *(off-screen)* | — *(Insert)* | 6 dtk |
| **02** | `S01_02_senior_point_stage.png` | Low-Angle Stage MCU *(mendongak)* | `[VO: SENIOR PANITIA]` | Bicara | 7 dtk |
| **03** | `S01_03_lesley_high_angle_spotlight.png` | High-Angle Overhead 3/4 *(menyorot turun)* | `[VO: NARATOR]` | **TERTUTUP** | 7 dtk |
| **04** | `S02_01_lesley_hold_folder_defiant.png` | Eye-Level Tight MCU → Push-In | `[VO: LESLEY]` | Bicara | 8 dtk |
| **05** | `S02_02_alice_step_mic_3quarter.png` | 3/4 Stage Medium Shot | `[VO: ALICE]` *(pura-pura ramah)* | Bicara | 8 dtk |
| **06** | `S02_03_alice_ecu_45deg_threat.png` | 45° Side Extreme Close-Up | `[VO: ALICE]` *(ancam polisi)* | Bicara | 7 dtk |
| **07** | `S02_04_chou_stand_protest.png` | Dynamic Low-Angle 3/4 Rising | `[VO: CHOU]` *(protes keras)* | Bicara | 7 dtk |
| **08** | `S02_05_alice_cold_dutch_cu.png` | Slight Dutch-Angle Tight Front CU | `[VO: ALICE]` *(ancam beasiswa Chou)* | Bicara | 7 dtk |
| **09** | `S02_06_chou_frozen_reaction.png` | Tight Eye-Level Reaction CU | `[VO: NARATOR]` | **TERTUTUP** | 7 dtk |
| **10** | `S02_07_aamon_vip_profile.png` | Side-3/4 VIP Seat MCU | `[VO: NARATOR]` | **TERTUTUP** | 6 dtk |
| **11** | `S03_01_tigreal_hero_entrance.png` | Low-Angle Hero Medium Entrance | `[VO: TIGREAL]` *(memotong tegas)* | Bicara | 8 dtk |
| **12** | `S03_02_miya_bem_3quarter.png` | Clean 3/4 Eye-Level MCU | `[VO: MIYA]` *(aturan 3 hari)* | Bicara | 8 dtk |
| **13** | `S03_03_alice_stiff_smile_cu.png` | Tight Front Close-Up | `[VO: ALICE]` *(ultimatum 3 hari)* | Bicara | 8 dtk |
| **14** | `S03_04_lesley_backlit_relief.png` | Soft Golden Backlit Close-Up | `[VO: NARATOR]` *(jembatan ke koridor)* | **TERTUTUP** | 7 dtk |
| **15** | `S04_01_lesley_corridor_pillar.png` | Moody Sunlit Corridor Medium Shot | `[VO: LESLEY (BATIN)]` *(echo)* | **TERTUTUP** | 8 dtk |
| **16** | `S04_02_gusion_hand_envelope_macro.png` | Macro Side-Angle Insert Shot | `[VO: GUSION]` *("Nih. Ambil.")* | — *(Insert)* | 6 dtk |
| **17** | `S04_03_lesley_whip_up_shock.png` | Slightly Low-Angle Reaction CU | `[VO: LESLEY]` *("Gusion?! Apa ini?!")* | Bicara | 6 dtk |
| **18** | `S04_04_gusion_corridor_backlit.png` | Dramatic 3/4 Low-Angle Backlit → Push-In | `[VO: GUSION]` + `[VO: NARATOR]` *(Cliffhanger!)* | Bicara → Tatap | 8 dtk *(+ hold 3 dtk)* |

---

## TAHAP 0 — 2 CHARACTER TURNAROUND SHEETS BARU (Gemini 16:9)

### 0A. `CHAR_TIGREAL_REF.png` (Pak Tigreal — Kepala Kemahasiswaan)
```text
Character turnaround reference sheet showing 3 clean full-body-to-knee views (front view, 3/4 view, side profile) of the exact same 43-year-old broad-shouldered authoritative East Asian male university professor named Tigreal on a clean neutral light grey studio background. Neat short dark brown hair with subtle silver strands at the temples, neatly trimmed short dark beard, firm honest dark brown eyes, strong square jaw. Wearing a crisp white dress shirt, tailored dark brown tweed vest, dark navy silk tie, dark charcoal tailored trousers, leather belt, and holding a slim dark brown leather clipboard. 100% photorealistic live-action Chinese campus TV drama casting sheet, real human photography shot on ARRI Alexa 35mm cinema camera, natural studio lighting, NOT anime, NOT 3D render, NOT CGI, 4K, horizontal 16:9 sheet, no text labels.
```

### 0B. `CHAR_MIYA_REF.png` (Miya — Ketua BEM Universitas Land of Dawn)
```text
Character turnaround reference sheet showing 3 clean full-body-to-knee views (front view, 3/4 view, side profile) of the exact same 21-year-old graceful East Asian female university student council president named Miya on a clean neutral light grey studio background. Long straight pale silver-blue dyed hair tied neatly half-up with a dark navy satin ribbon, calm clear grey-blue eyes, fair skin, poised intelligent expression. Wearing a tailored light pastel-blue and crisp white luxury university student council blazer with a small gold president crest badge on the left lapel, white collared blouse, dark navy ribbon bow at collar, and neat navy pleated skirt. 100% photorealistic live-action Chinese campus TV drama casting sheet, real human photography shot on ARRI Alexa 35mm cinema camera, natural studio lighting, NOT anime, NOT 3D render, NOT CGI, 4K, horizontal 16:9 sheet, no text labels.
```

---

## SCENE 1: HOOK — PENGHINAAN DI DEPAN 1.000 MAHASISWA (`0:00 – 0:20`)

### SHOT 01 — `S01_01_red_folder_drop.png` (Low-Angle Floor Insert)
- **VO (`[VO: SENIOR PANITIA]` off-screen):** *"Lesley Vance! Hasil verifikasi pagi ini menyatakan data nilai dan berkas beasiswamu terindikasi palsu!"*
- **Prompt Start Frame (9:16):**
```text
Dramatic low-angle floor-level close-up insert shot of a bright crimson-red cardboard scholarship dossier folder stamped with bold dark text "BEASISWA DIBEKUKAN" lying open with scattered white official grade papers on the dark polished wooden aisle floor of a grand luxury university auditorium, right next to the tip of a female student's neat black leather oxford shoes, dramatic stage spotlight beam illuminating the red folder, blurred red velvet auditorium seats in background, 100% photorealistic live-action Chinese campus TV drama film still, shot on ARRI Alexa 35mm cinema camera, NOT anime, NOT 3D render, NOT CGI, 4K, vertical 9:16 framing, no faces.
```
- **Prompt Google Flow Veo 3.1 (`Frames to Video`):**
```text
A vertical 9:16 portrait live-action shot starting strictly from the first reference frame. Floor-level low-angle close-up, fast smooth cinematic push-in toward the crimson-red folder on the dark polished auditorium floor as two loose white paper sheets gently flutter and settle beside the black oxford shoes under the harsh spotlight. Ultra-stable folder shape and text, zero morphing, zero jitter. Ambient sound: sharp slap of heavy paper folder hitting wooden floor followed by shocked gasps and murmuring crowd in a huge hall.
```

### SHOT 02 — `S01_02_senior_point_stage.png` (Low-Angle Stage MCU)
- **Ref Wajah:** `google-flow/part-01/frames/S05_03_senior_panitia_mic.png`
- **VO (`[VO: SENIOR PANITIA]`):** *"Kampus ini bukan tempat untuk penipu! Silakan keluar dari aula sekarang juga!"*
- **Prompt Start Frame (9:16):**
```text
Low-angle medium close-up looking slightly upward at the exact same arrogant 22-year-old East Asian male senior student committee officer from the reference image, wearing a dark navy university blazer with a red committee lanyard badge, standing behind a gleaming wooden auditorium podium with a gooseneck microphone, pointing his right index finger sharply downward and forward with a smug condescending glare, massive grand auditorium chandelier and warm stage beams behind him, 100% photorealistic live-action Chinese campus TV drama film still, shot on ARRI Alexa 35mm cinema camera, NOT anime, NOT 3D render, NOT CGI, 4K, vertical 9:16 framing, anatomically accurate five fingers.
```
- **Prompt Google Flow Veo 3.1 (`Frames to Video`):**
```text
A vertical 9:16 portrait live-action shot starting strictly from the first reference frame, maintaining exact actor face, dark navy blazer, and red committee lanyard. Low-angle medium close-up, subtle steady push-in. Action: the arrogant male senior leans slightly toward the podium microphone, narrows his eyes with smug authority, and speaks loudly while gesturing firmly downward with his pointing hand, clear natural lip movement. Zero finger distortion, zero face drift, zero jitter. Ambient sound: loud auditorium PA microphone reverb and tense crowd murmur.
```

### SHOT 03 — `S01_03_lesley_high_angle_spotlight.png` (High-Angle Overhead 3/4)
- **Ref Wajah:** `assets/characters/CHAR_LESLEY_REF.png`
- **VO (`[VO: NARATOR]` — MULUT TERTUTUP!):** *"Seketika, seribu pasang mata menatap tajam ke arah Lesley. Bagi anak-anak konglomerat di ruangan ini, anak beasiswa yang dituduh curang adalah tontonan paling memalukan."*
- **Prompt Start Frame (9:16):**
```text
Dramatic high-angle three-quarter shot looking down at Lesley from the reference image, 19-year-old East Asian female university freshman with long wavy crimson-red hair, slender black modern eyepatch strictly over her right eye, sharp amber-brown left eye, fair skin, wearing a neat white collared shirt under a light beige knitted vest and vintage black DSLR camera strap around her neck, standing tall and motionless alone in the dark auditorium aisle under a harsh bright overhead spotlight while rows of blurred seated wealthy students turn their heads to stare and whisper at her, mouth strictly closed, jaw set firmly, 100% photorealistic live-action Chinese campus TV drama film still, shot on ARRI Alexa 35mm cinema camera, NOT anime, NOT 3D render, NOT CGI, 4K, vertical 9:16 framing.
```
- **Prompt Google Flow Veo 3.1 (`Frames to Video`):**
```text
A vertical 9:16 portrait live-action shot starting strictly from the first reference frame, preserving identical actress face, crimson-red wavy hair, black eyepatch strictly on her RIGHT eye, white shirt, beige knit vest, and DSLR strap. High-angle slow cinematic descent push-in toward Lesley. Action: she stands completely proud and still with her mouth strictly closed under the blinding overhead spotlight, shoulders squared, amber-brown left eye locking straight ahead without flinching while blurred seated students around her shift subtly and whisper. Mouth stays closed throughout (narration voiceover only), zero eyepatch switching, zero face warping, zero jitter. Ambient sound: hushed hostile auditorium whispers and low dramatic tension hum.
```

---

## SCENE 2: ESKALASI — PERLAWANAN LESLEY, TIPU DAYA ALICE & ANCAMAN KE CHOU (`0:20 – 1:11`)

### SHOT 04 — `S02_01_lesley_hold_folder_defiant.png` (Eye-Level Tight MCU → Push-In)
- **Ref Wajah:** `assets/characters/CHAR_LESLEY_REF.png`
- **VO (`[VO: LESLEY]`):** *"Saya lulus tes beasiswa murni dan punya nilai resmi! Kalau kampus ini menuduh saya memalsukan berkas—tunjukkan buktinya sekarang!"*
- **Prompt Start Frame (9:16):**
```text
Eye-level tight medium close-up of Lesley from the reference image, 19-year-old East Asian female university freshman with long wavy crimson-red hair, slender black modern eyepatch strictly over her right eye, fierce amber-brown left eye, fair skin, wearing a neat white collared shirt under a light beige knitted vest and vintage black DSLR camera strap, firmly clutching the crimson-red folder against her chest while tilting her chin up with fearless defiance toward the auditorium stage, warm golden stage backlight rimming her hair, blurred auditorium crowd behind, 100% photorealistic live-action Chinese campus TV drama film still, shot on ARRI Alexa 35mm cinema camera, NOT anime, NOT 3D render, NOT CGI, 4K, vertical 9:16 framing.
```
- **Prompt Google Flow Veo 3.1 (`Frames to Video`):**
```text
A vertical 9:16 portrait live-action shot starting strictly from the first reference frame, preserving exact actress face, crimson-red wavy hair, black eyepatch strictly on her RIGHT eye, beige knit vest, and crimson folder held steadily. Eye-level slow confident push-in. Action: the young woman squares her shoulders, locks her fierce amber-brown left eye upward toward the stage, and speaks loudly and clearly with natural sharp lip movement demanding proof. Eyepatch strictly locked on right eye, zero finger distortion, zero face morphing, zero jitter. Ambient sound: clear courageous female voice echoing slightly in a hushed auditorium.
```

### SHOT 05 — `S02_02_alice_step_mic_3quarter.png` (3/4 Stage Medium Shot)
- **Ref Wajah:** `assets/characters/CHAR_ALICE_REF.png`
- **VO (`[VO: ALICE]`):** *"Aduh, Nak Lesley... jangan emosi dulu. Ibu tahu pasti berat bagi keluarga kurang mampu untuk masuk ke kampus ini."*
- **Prompt Start Frame (9:16):**
```text
Three-quarter medium shot of Alice from the reference image, 35-year-old glamorous East Asian female vice-chancellor with long glossy wavy jet-black hair, piercing dark crimson eyes, refined burgundy lipstick, gentle manipulative sympathetic smile, wearing a tailored crimson-and-black designer blazer suit, black silk blouse, and dark pearl drop earrings, stepping gracefully up to the wooden auditorium stage podium microphone with one poised hand resting gently near the podium edge, warm luxury auditorium chandeliers softly blurred behind, 100% photorealistic live-action Chinese campus TV drama film still, shot on ARRI Alexa 35mm cinema camera, NOT anime, NOT 3D render, NOT CGI, 4K, vertical 9:16 framing.
```
- **Prompt Google Flow Veo 3.1 (`Frames to Video`):**
```text
A vertical 9:16 portrait live-action shot starting strictly from the first reference frame, preserving identical actress face, wavy jet-black hair, burgundy lipstick, pearl drop earrings, and crimson-and-black blazer. Three-quarter stage medium shot, subtle smooth dolly-in. Action: the elegant vice-chancellor tilts her head slightly with fake maternal warmth and speaks smoothly into the microphone with calm, measured natural lip movement while her dark crimson eyes remain calculating. Zero hand glitches, zero face drift, zero blazer color shift. Ambient sound: soft smooth PA microphone voice and quiet tense auditorium.
```

### SHOT 06 — `S02_03_alice_ecu_45deg_threat.png` (45° Side Extreme Close-Up)
- **Ref Wajah:** `assets/characters/CHAR_ALICE_REF.png`
- **VO (`[VO: ALICE]`):** *"Demi menjaga nama baik Yayasan Paxley, lebih baik kamu mengundurkan diri baik-baik hari ini... sebelum kami laporkan ke polisi."*
- **Prompt Start Frame (9:16):**
```text
45-degree side-angle extreme close-up of Alice from the reference image, 35-year-old elegant East Asian female vice-chancellor with long glossy wavy black hair, piercing dark crimson eyes, burgundy lipstick, dark pearl drop earrings, crimson-and-black blazer collar visible, her polite smile sharpening into a chilling subtle threat under moody golden auditorium rim lighting, shallow depth of field, 100% photorealistic live-action Chinese campus TV drama film still, shot on ARRI Alexa 35mm cinema camera, NOT anime, NOT 3D render, NOT CGI, 4K, vertical 9:16 framing.
```
- **Prompt Google Flow Veo 3.1 (`Frames to Video`):**
```text
A vertical 9:16 portrait live-action shot starting strictly from the first reference frame, identical actress face, pearl earrings, and burgundy lipstick. 45-degree side-angle extreme close-up, very slow dramatic creep-in. Action: her polite smile cools slightly as her dark crimson eyes narrow subtly and she speaks softly with controlled poised lip movement delivering a veiled threat. Zero face morphing, zero eye warping, zero jitter. Ambient sound: soft menacing auditorium microphone reverb and faint eerie cello tone.
```

### SHOT 07 — `S02_04_chou_stand_protest.png` (Dynamic Low-Angle 3/4 Rising)
- **Ref Wajah:** `assets/characters/CHAR_CHOU_REF.png`
- **VO (`[VO: CHOU]`):** *"Eh, nggak bisa gitu dong, Bu! Masa baru dituduh sepihak langsung disuruh keluar?! Mana keadilannya?!"*
- **Prompt Start Frame (9:16):**
```text
Dynamic low-angle three-quarter medium shot of the exact 20-year-old athletic East Asian male university freshman from the reference image, short spiky jet-black hair, bright energetic dark-brown eyes, indignant protective expression, wearing an unzipped mustard-amber and charcoal-black zip-up athletic sports jacket over a crisp white crewneck t-shirt, standing abruptly upright from dark-red velvet auditorium seats while shocked blurred freshmen seated beside him look up in alarm, warm luxury auditorium lighting, 100% photorealistic live-action Chinese campus TV drama film still, shot on ARRI Alexa 35mm cinema camera, NOT anime, NOT 3D render, NOT CGI, 4K, vertical 9:16 framing.
```
- **Prompt Google Flow Veo 3.1 (`Frames to Video` — *Anti-Filter Safe!*):**
```text
A vertical 9:16 portrait live-action shot starting strictly from the first reference frame, maintaining exact 20-year-old athletic East Asian male freshman face, spiky jet-black hair, white t-shirt, and mustard-amber charcoal athletic zip-up jacket. Low-angle three-quarter shot, slight energetic upward tilt-in. Action: the athletic young freshman stands tall with a fierce protective glare toward the stage and shouts an impassioned protest with natural clear lip movement and slight shoulder tension. Zero extra hands, zero background face warping, zero jacket color drift, zero jitter. Ambient sound: passionate young male voice protesting across the auditorium, startled student murmurs.
```

### SHOT 08 — `S02_05_alice_cold_dutch_cu.png` (Slight Dutch-Angle Tight Front CU)
- **Ref Wajah:** `assets/characters/CHAR_ALICE_REF.png`
- **VO (`[VO: ALICE]`):** *"Mahasiswa baru di barisan tengah... kamu mau berkas beasiswamu ikut diperiksa juga?"*
- **Prompt Start Frame (9:16):**
```text
Slight dutch-angle tight front close-up of Alice from the reference image, 35-year-old East Asian female vice-chancellor with glossy wavy black hair, burgundy lipstick, crimson-and-black blazer, dark pearl drop earrings, standing at the auditorium stage microphone, her fake warm smile frozen completely ice-cold as her piercing dark crimson eyes lock sharply onto someone in the middle audience row, moody high-contrast stage lighting, 100% photorealistic live-action Chinese campus TV drama film still, shot on ARRI Alexa 35mm cinema camera, NOT anime, NOT 3D render, NOT CGI, 4K, vertical 9:16 framing.
```
- **Prompt Google Flow Veo 3.1 (`Frames to Video`):**
```text
A vertical 9:16 portrait live-action shot starting strictly from the first reference frame, preserving exact actress face, black hair, pearl earrings, and crimson-black blazer. Slight dutch-angle static tight close-up. Action: her smile freezes for half a second, her dark crimson eyes shift razor-sharp toward the center audience, and she speaks slowly with chilling calm lip movement delivering a quiet threat. Zero face warping, zero jitter. Ambient sound: sudden dead silence in the auditorium broken only by her icy amplified voice.
```

### SHOT 09 — `S02_06_chou_frozen_reaction.png` (Tight Eye-Level Reaction CU)
- **Ref Wajah:** `assets/characters/CHAR_CHOU_REF.png`
- **VO (`[VO: NARATOR]` — MULUT TERTUTUP!):** *"Chou langsung terdiam kaku. Di bawah senyum manis Wakil Rektor Alice, satu kalimat saja cukup menghancurkan masa depan siapa pun di ruangan itu..."*
- **Prompt Start Frame (9:16):**
```text
Tight eye-level reaction close-up of the exact 20-year-old athletic East Asian male university freshman from the reference image, short spiky jet-black hair, dark-brown eyes wide with stunned frustration, jaw tightly clenched, mouth strictly closed, wearing an unzipped mustard-amber and charcoal-black athletic zip-up jacket over a white t-shirt, frozen standing in the auditorium aisle with blurred worried students seated behind him, tense warm indoor lighting, 100% photorealistic live-action Chinese campus TV drama film still, shot on ARRI Alexa 35mm cinema camera, NOT anime, NOT 3D render, NOT CGI, 4K, vertical 9:16 framing.
```
- **Prompt Google Flow Veo 3.1 (`Frames to Video` — *Anti-Filter Safe!*):**
```text
A vertical 9:16 portrait live-action shot starting strictly from the first reference frame, keeping exact 20-year-old male freshman face, spiky jet-black hair, and mustard-amber charcoal athletic jacket. Static tight reaction close-up, slow subtle push-in. Action: the young freshman's jaw clenches tight, he swallows hard with his mouth strictly closed, his eyes darting briefly down in helpless anger before locking back toward the stage. Mouth stays completely closed (narration voiceover only), zero talking motion, zero face drift, zero jitter. Ambient sound: tense heavy silence in the grand auditorium.
```

### SHOT 10 — `S02_07_aamon_vip_profile.png` (Side-3/4 VIP Seat MCU)
- **Ref Wajah:** `assets/characters/CHAR_AAMON_REF.png`
- **VO (`[VO: NARATOR]` — MULUT TERTUTUP!):** *"...sementara di kursi VIP panggung, Aamon Paxley hanya duduk diam menonton tanpa berkedip sedikit pun."*
- **Prompt Start Frame (9:16):**
```text
Side-three-quarter medium close-up of Aamon from the reference image, 26-year-old aristocratic East Asian male university foundation chairman with sleek combed-back platinum-silver-tinted dark hair, sharp cold grey-blue eyes, wearing a tailored charcoal-navy luxury three-piece suit, crisp white shirt, black silk tie, and a gleaming small silver sword lapel pin on his left lapel, seated motionless with calm unreadable expression and mouth strictly closed in a dark red velvet VIP armchair on the grand auditorium stage wing, warm dramatic spotlight catching the silver lapel pin, 100% photorealistic live-action Chinese campus TV drama film still, shot on ARRI Alexa 35mm cinema camera, NOT anime, NOT 3D render, NOT CGI, 4K, vertical 9:16 framing.
```
- **Prompt Google Flow Veo 3.1 (`Frames to Video`):**
```text
A vertical 9:16 portrait live-action shot starting strictly from the first reference frame, preserving exact actor face, sleek dark-silver hair, charcoal-navy suit, and silver sword lapel pin. Slow smooth cinematic push-in toward Aamon seated in the VIP row. Action: he sits utterly composed and motionless with his mouth strictly closed, his cold grey-blue eyes watching the drama unfold without a single blink of sympathy as golden stage light subtly glints off the silver sword pin on his lapel. Mouth stays completely closed (narration voiceover only), zero morphing, zero jitter. Ambient sound: distant hushed auditorium ambience and subtle deep suspense drone.
```

---

## SCENE 3: THE TURN — INTERVENSI PAK TIGREAL & MIYA (`1:11 – 1:48`)

### SHOT 11 — `S03_01_tigreal_hero_entrance.png` (Low-Angle Hero Medium Entrance)
- **Ref Wajah:** `assets/characters/CHAR_TIGREAL_REF.png` *(BARU!)*
- **VO (`[VO: TIGREAL]`):** *"Tunggu sebentar, Bu Wakil Rektor! Berdasarkan pasal disiplin Universitas Land of Dawn, mahasiswa tidak bisa dicoret sepihak tanpa Sidang Komite Pembuktian!"*
- **Prompt Start Frame (9:16):**
```text
Low-angle hero medium shot of Tigreal from the reference image, 43-year-old broad-shouldered authoritative East Asian male university professor with neat short dark-brown hair with subtle silver at temples, neatly trimmed short beard, firm honest dark-brown eyes, wearing a crisp white dress shirt, dark brown tweed vest, dark navy silk tie, and firmly holding a dark brown leather clipboard in his left hand, striding boldly onto the sunlit side of the grand university auditorium stage under dramatic warm spotlights, commanding dignified posture, 100% photorealistic live-action Chinese campus TV drama film still, shot on ARRI Alexa 35mm cinema camera, NOT anime, NOT 3D render, NOT CGI, 4K, vertical 9:16 framing, anatomically accurate five fingers.
```
- **Prompt Google Flow Veo 3.1 (`Frames to Video`):**
```text
A vertical 9:16 portrait live-action shot starting strictly from the first reference frame, preserving exact professor face, trimmed beard, dark brown tweed vest, navy tie, and leather clipboard. Low-angle hero push-in. Action: the authoritative professor takes one firm step forward, lifts his chin looking steadily toward the podium, and speaks loudly with commanding natural lip movement while holding his clipboard firmly steady. Zero finger glitches, zero beard flickering, zero face warping, zero jitter. Ambient sound: heavy decisive footsteps on wooden stage and resonant authoritative male voice echoing in the auditorium.
```

### SHOT 12 — `S03_02_miya_bem_3quarter.png` (Clean 3/4 Eye-Level MCU)
- **Ref Wajah:** `assets/characters/CHAR_MIYA_REF.png` *(BARU!)*
- **VO (`[VO: MIYA]`):** *"Benar, Bu. Sebagai Ketua BEM, saya menyaksikan data Lesley lolos verifikasi minggu lalu. Lesley berhak mendapat tiga hari untuk pembuktian!"*
- **Prompt Start Frame (9:16):**
```text
Clean three-quarter eye-level medium close-up of Miya from the reference image, 21-year-old graceful East Asian female university student council president with long straight pale silver-blue hair tied neatly half-up with a dark navy satin ribbon, calm intelligent clear grey-blue eyes, fair skin, wearing a tailored light pastel-blue and crisp white student council blazer with a small gold president crest badge on the left lapel, holding a slim navy hardcover campus regulation book neatly against her side, standing composed and dignified on the grand university auditorium stage under warm spotlights, 100% photorealistic live-action Chinese campus TV drama film still, shot on ARRI Alexa 35mm cinema camera, NOT anime, NOT 3D render, NOT CGI, 4K, vertical 9:16 framing.
```
- **Prompt Google Flow Veo 3.1 (`Frames to Video`):**
```text
A vertical 9:16 portrait live-action shot starting strictly from the first reference frame, maintaining exact actress face, pale silver-blue half-up hair with dark navy ribbon, light-blue and white blazer, and gold president badge. Static clean three-quarter medium close-up. Action: the poised student council president gives one calm dignified nod toward the podium and speaks clearly and firmly with smooth natural lip movement while keeping her posture graceful and steady. Hair ribbon and gold badge remain completely consistent, zero face drift, zero jitter. Ambient sound: crisp articulate young female voice in a hushed grand auditorium.
```

### SHOT 13 — `S03_03_alice_stiff_smile_cu.png` (Tight Front Close-Up)
- **Ref Wajah:** `assets/characters/CHAR_ALICE_REF.png`
- **VO (`[VO: ALICE]`):** *"Baiklah, kalau Pak Tigreal dan Ketua BEM bersikeras. Tiga hari! Jika gagal membawa bukti kuat, Lesley Vance... kamu keluar selamanya!"*
- **Prompt Start Frame (9:16):**
```text
Tight front close-up of Alice from the reference image, 35-year-old elegant East Asian female vice-chancellor with glossy wavy black hair, piercing dark crimson eyes, burgundy lipstick, dark pearl drop earrings, crimson-and-black designer blazer, standing at the auditorium podium microphone, jaw subtly tense as she forces a stiff icy smile while glaring coldly downward toward Lesley, dramatic warm auditorium stage lighting, 100% photorealistic live-action Chinese campus TV drama film still, shot on ARRI Alexa 35mm cinema camera, NOT anime, NOT 3D render, NOT CGI, 4K, vertical 9:16 framing.
```
- **Prompt Google Flow Veo 3.1 (`Frames to Video`):**
```text
A vertical 9:16 portrait live-action shot starting strictly from the first reference frame, identical actress face, burgundy lipstick, pearl earrings, and crimson-black blazer. Tight static close-up with very slow push-in. Action: her eyelid twitches microscopically in suppressed irritation before she forces a stiff cold smile and speaks firmly with controlled sharp lip movement issuing a three-day ultimatum. Zero face morphing, zero jitter. Ambient sound: tense auditorium silence with crisp amplified female voice.
```

### SHOT 14 — `S03_04_lesley_backlit_relief.png` (Soft Golden Backlit Close-Up)
- **Ref Wajah:** `assets/characters/CHAR_LESLEY_REF.png`
- **VO (`[VO: NARATOR]` — MULUT TERTUTUP!):** *"Untuk pertama kalinya, tameng kekuasaan Alice tertahan! Namun waktu tiga hari sangat sempit untuk melawan penguasa kampus. Begitu acara selesai..."*
- **Prompt Start Frame (9:16):**
```text
Soft warm backlit close-up of Lesley from the reference image, 19-year-old East Asian female university freshman with long wavy crimson-red hair, slender black modern eyepatch strictly over her right eye, glowing amber-brown left eye, wearing a neat white collared shirt under a light beige knitted vest and vintage black DSLR camera strap, standing in the auditorium aisle with mouth strictly closed, subtle quiet relief softening her shoulders as fresh determination lights up her left eye, blurred warm auditorium bokeh behind, 100% photorealistic live-action Chinese campus TV drama film still, shot on ARRI Alexa 35mm cinema camera, NOT anime, NOT 3D render, NOT CGI, 4K, vertical 9:16 framing.
```
- **Prompt Google Flow Veo 3.1 (`Frames to Video`):**
```text
A vertical 9:16 portrait live-action shot starting strictly from the first reference frame, preserving exact actress face, crimson-red hair, black eyepatch strictly on her RIGHT eye, and beige knit vest. Soft backlit close-up, slow emotional push-in. Action: Lesley exhales a quiet breath of relief with her mouth strictly closed, her tense shoulders dropping slightly before her amber-brown left eye sharpens with renewed fierce resolve. Mouth remains completely closed (narration voiceover only), zero eyepatch drift, zero face morphing, zero jitter. Ambient sound: gradual fading auditorium murmur transitioning smoothly into quiet suspense music.
```

---

## SCENE 4: CLIFFHANGER — HADANGAN GUSION DI KORIDOR SEPI (`1:48 – 2:25`)

### SHOT 15 — `S04_01_lesley_corridor_pillar.png` (Moody Sunlit Corridor Medium Shot)
- **Ref Wajah:** `assets/characters/CHAR_LESLEY_REF.png`
- **VO (`[VO: LESLEY (BATIN)]` — MULUT TERTUTUP, ECHO REVERB!):** *"Tiga hari... bagaimana caranya aku mencari bukti di kampus sebesar ini sendirian?"*
- **Prompt Start Frame (9:16):**
```text
Moody medium shot of Lesley from the reference image, 19-year-old East Asian female university freshman with long wavy crimson-red hair, slender black modern eyepatch strictly over her right eye, slightly glassy amber-brown left eye, wearing a neat white collared shirt under a light beige knitted vest, dark navy pleated skirt, and vintage black DSLR camera strap, leaning wearily with her back against a tall cream marble pillar in a quiet empty luxury university corridor bathed in warm late-afternoon golden sunlight streaming through tall arched windows, clutching the crimson-red folder tightly to her chest, mouth strictly closed, melancholic vulnerable mood, 100% photorealistic live-action Chinese campus TV drama film still, shot on ARRI Alexa 35mm cinema camera, NOT anime, NOT 3D render, NOT CGI, 4K, vertical 9:16 framing.
```
- **Prompt Google Flow Veo 3.1 (`Frames to Video`):**
```text
A vertical 9:16 portrait live-action shot starting strictly from the first reference frame, preserving exact actress face, crimson-red wavy hair, black eyepatch strictly on her RIGHT eye, beige knit vest, DSLR camera, and crimson folder. Slow gentle emotional push-in along the sunlit marble corridor. Action: Lesley leans softly against the marble pillar with her mouth strictly closed, lowers her gaze briefly in quiet exhaustion as warm late-afternoon dust motes drift through the golden sunlight, then blinks back emotion without speaking. Mouth stays completely closed (internal monologue only), zero eyepatch switching, zero face morphing, zero jitter. Ambient sound: quiet empty marble hallway ambience and soft approaching leather footsteps in the distance.
```

### SHOT 16 — `S04_02_gusion_hand_envelope_macro.png` (Macro Side-Angle Insert Shot)
- **VO (`[VO: GUSION]` off-screen):** *"Nih. Ambil."*
- **Prompt Start Frame (9:16):**
```text
Macro side-angle close-up insert shot of a young man's neat hand wearing a sleek minimalist silver luxury wristwatch and dark navy gold-trimmed university blazer cuff entering from screen right, extending a crisp sealed white document envelope stamped with a small clean blue digital archive barcode label directly into sharp foreground focus, warm golden late-afternoon sunlight illuminating the blurred cream marble university corridor behind, 100% photorealistic live-action Chinese campus TV drama film still, shot on ARRI Alexa 35mm cinema camera, NOT anime, NOT 3D render, NOT CGI, 4K, vertical 9:16 framing, anatomically accurate five fingers.
```
- **Prompt Google Flow Veo 3.1 (`Frames to Video`):**
```text
A vertical 9:16 portrait live-action shot starting strictly from the first reference frame. Macro static close-up insert shot. Action: the young man's hand wearing the sleek silver wristwatch and dark navy gold-trimmed blazer cuff smoothly extends the crisp sealed white envelope forward a few inches into sharp focus and holds completely rock-steady. Anatomically accurate five fingers, stable watch dial and crisp paper edges, zero melting paper, zero jitter. Ambient sound: crisp paper rustle and sudden stop of leather shoes on marble floor.
```

### SHOT 17 — `S04_03_lesley_whip_up_shock.png` (Slightly Low-Angle Reaction CU)
- **Ref Wajah:** `assets/characters/CHAR_LESLEY_REF.png`
- **VO (`[VO: LESLEY]`):** *"Gusion?! Apa ini?!"*
- **Prompt Start Frame (9:16):**
```text
Slightly low-angle tight reaction close-up of Lesley from the reference image, 19-year-old East Asian female university freshman with long wavy crimson-red hair, slender black modern eyepatch strictly over her right eye, amber-brown left eye wide with genuine surprise, wearing a neat white collared shirt under a light beige knitted vest and vintage black DSLR camera strap, snapping her head upward to stare in disbelief at someone standing right beside her in a warm golden sunlit cream marble university corridor, shallow depth of field, 100% photorealistic live-action Chinese campus TV drama film still, shot on ARRI Alexa 35mm cinema camera, NOT anime, NOT 3D render, NOT CGI, 4K, vertical 9:16 framing.
```
- **Prompt Google Flow Veo 3.1 (`Frames to Video`):**
```text
A vertical 9:16 portrait live-action shot starting strictly from the first reference frame, preserving exact actress face, crimson-red hair, black eyepatch strictly on her RIGHT eye, white shirt, and beige vest. Quick subtle tilt-up into tight close-up. Action: Lesley glances briefly down at an off-screen envelope then whips her gaze sharply upward in genuine shock and speaks quickly in disbelief with natural clear lip movement. Eyepatch locked strictly on right eye, zero face warping, zero jitter. Ambient sound: quiet corridor echo and sudden startled gasp.
```

### SHOT 18 — `S04_04_gusion_corridor_backlit.png` (Dramatic 3/4 Low-Angle Backlit → Push-In)
- **Ref Wajah:** `assets/characters/CHAR_GUSION_REF.png`
- **VO (`[VO: GUSION]` → `[VO: NARATOR]` Cliffhanger!):**
  - **GUSION:** *"Catatan jam akses ruang administrasi pagi tadi. Jangan salah paham—aku nggak peduli sama urusanmu. Aku cuma benci melihat permainan kotor di kampus keluargaku sendiri."*
  - **NARATOR:** *"Bantuan dari musuh sendiri... atau justru jebakan baru dari Keluarga Paxley?!"*
- **Prompt Start Frame (9:16):**
```text
Dramatic three-quarter slightly low-angle backlit portrait of Gusion from the reference image, 20-year-old handsome East Asian male university student with sharp spiky dark-brown hair, piercing ice-blue eyes, sharp jawline, small silver stud earring on his left ear, wearing a tailored dark navy and gold-trimmed luxury university blazer jacket over a fitted black crewneck t-shirt, standing coolly near a sunlit cream marble corridor pillar with warm late-afternoon golden sunbeams rimming his hair and shoulders, glancing slightly sideways with a cool guarded aloof expression, 100% photorealistic live-action Chinese campus TV drama film still, shot on ARRI Alexa 35mm cinema camera, NOT anime, NOT 3D render, NOT CGI, 4K, vertical 9:16 framing.
```
- **Prompt Google Flow Veo 3.1 (`Frames to Video`):**
```text
A vertical 9:16 portrait live-action shot starting strictly from the first reference frame, preserving identical actor face, sharp dark-brown hair, piercing ice-blue eyes, silver stud earring on left ear, and dark navy gold-trimmed blazer over black t-shirt. Dramatic three-quarter low-angle slow cinematic push-in. Action: Gusion begins glancing slightly sideways with cool aloof restraint, then shifts his piercing ice-blue eyes directly toward the camera and speaks calmly in a low steady voice with crisp natural lip movement, holding a sharp intense gaze at the end. Zero face morphing, zero earring disappearing, zero wardrobe change, zero jitter. Ambient sound: quiet golden-hour hallway silence building into a dramatic cinematic bass swell.
```
