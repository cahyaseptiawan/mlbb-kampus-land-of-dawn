# Paket Produksi Google Flow (Veo 3 / Veo 3.1) — PART 01: "Uangmu Nggak Bisa Beli Harga Diriku!"

> **Panduan Cepat Pakai di Google Flow (`https://labs.google/fx/tools/flow`):**
> 1. Buat Project baru di Google Flow, pastikan rasio di pojok kanan/pengaturan dipilih **`Portrait (9:16)`**.
> 2. Pilih mode **`Frames to Video`** *(PALING ANTI-GLITCH!)* → unggah file gambar Start Frame dari folder `google-flow/part-01/frames/` sesuai nomor adegan di bawah, lalu *copy-paste* **`PROMPT GOOGLE FLOW`** persis di bawahnya.
> 3. Jika ingin membuat variasi sudut tambahan menggunakan mode **`Ingredients to Video`**, unggah potret tunggal terisolasi dari folder `google-flow/part-01/ingredients/` (`ING_LESLEY_FRONT.png`, `ING_GUSION_FRONT.png`, dll. — **bukan lembar 3-orang**, agar Veo 3 tidak menggandakan tokoh!).
> 4. **Aturan Kunci Suara Permanen (Anti Berubah):**
>    - Untuk **konsistensi suara 100% dari Part 1 sampai Part 70**, matikan suara dialog Veo 3 di CapCut (cukup ambil **ambient SFX**-nya saja) lalu tempelkan audio VO terkunci dari `render/part-01/vo_clips/` (atau ElevenLabs Voice Lock kamu) — **mulut tertutup pada klip `[VO: NARATOR]` & `(BATIN)`**.
>    - Namun jika kamu ingin langsung mencoba **Native Audio Veo 3**, saya juga sudah menyertakan baris `Audio/Ambient Cue` yang tepat di akhir setiap prompt!

---

## Ringkasan 16 Adegan Terkunci (Part 01 — Total ±2:20 – 2:35)

| No | File Start Frame (`frames/`) | Mode Flow | Pembicara VO | Durasi Target |
| :--- | :--- | :--- | :--- | :--- |
| **01** | `S01_01_camera_drop.png` | Frames to Video | `[VO: GUSION]` *(off-screen)* + SFX Jatuh | 3–4 dtk |
| **02** | `S01_02_gusion_cold.png` | Frames to Video | `[VO: GUSION]` *(dialog dingin)* | 4 dtk |
| **03** | `S01_03_lesley_glare.png` | Frames to Video | `[VO: LESLEY]` *(balasan tajam)* | 4–5 dtk |
| **04** | `S02_01_lesley_gate.png` | Frames to Video | `[VO: NARATOR]` *(mulut tertutup!)* | 8 dtk *(extend 1x)* |
| **05** | `S02_02_harley_chat_phone.png` | Frames to Video | `[VO: LESLEY (BATIN)]` *(insert HP)* | 5 dtk |
| **06** | `S02_03_lesley_look_up.png` | Frames to Video | `[VO: LESLEY (BATIN)]` *(mulut tertutup!)* | 6–8 dtk |
| **07** | `S01_01_camera_drop.png` | Frames to Video | `[VO: NARATOR]` *(transisi tabrakan)* | 5 dtk |
| **08** | `S03_01_lesley_panic_camera.png` | Frames to Video | `[VO: LESLEY]` *(panik ambil kamera)* | 5 dtk |
| **09** | `S01_02_gusion_cold.png` | Frames to Video | `[VO: GUSION]` *(sarkastik)* | 4 dtk |
| **10** | `S03_03_gusion_money.png` | Frames to Video | `[VO: GUSION]` *(sodorkan uang)* | 6 dtk |
| **11** | `S01_03_lesley_glare.png` | Frames to Video | `[VO: LESLEY]` *(menepis tegas!)* | 6 dtk |
| **12** | `S03_05_gusion_surprised.png` | Frames to Video | *(Jeda reaksi hening 2–3 dtk)* | 3 dtk |
| **13** | `S04_01_chou_enter.png` | Frames to Video | `[VO: CHOU]` *(ceria melerai)* | 8 dtk |
| **14** | `S04_02_lesley_shock_paxley.png` | Frames to Video | `[VO: LESLEY]` *(tertegun "Paxley?")* | 5 dtk |
| **15** | `S05_01_aamon_podium.png` | Frames to Video | `[VO: NARATOR]` → `[VO: AAMON]` | 8 dtk |
| **16** | `S05_02_pin_insert.png` | Frames to Video | `[VO: LESLEY (BATIN)]` *(makro pin)* | 5 dtk |
| **17** | `S05_03_senior_panitia_mic.png` | Frames to Video | `[VO: SENIOR PANITIA]` *(mikrofon)* | 6 dtk |
| **18** | `S05_04_lesley_shock_aula.png` | Frames to Video | `[VO: SENIOR PANITIA]` *(reaksi syok)* | 5 dtk |
| **19** | `S05_05_alice_smirk.png` | Frames to Video | `[VO: NARATOR]` *(cliffhanger!)* | 5 dtk |

---

## SCENE 1: HOOK — KAMERA JATUH & ADU MULUT (`0:00 – 0:11`)

### SHOT 01 — Kamera Jatuh & Kopi Tumpah
- **Mode Google Flow:** `Frames to Video` (9:16 Portrait)
- **Start Frame:** `google-flow/part-01/frames/S01_01_camera_drop.png`

![S01_01_camera_drop](- **Start Frame:** `frames/S01_01_camera_drop.png`)
- **VO / Teks:** SFX *BRAK!* kamera jatuh + transisi masuk suara Gusion
- **Prompt Google Flow (Copy-Paste):**
```text
A vertical 9:16 portrait live-action film shot starting seamlessly from the first reference frame. Low-angle close-up on the vintage black DSLR camera resting on the polished cream marble university corridor floor next to the spilled iced coffee cup and scattered white papers. Fast smooth cinematic push-in toward the camera lens as tiny droplets of iced coffee spread gently across the marble tiles and a single paper edge shifts slightly from a passing breeze. Crisp morning sunlight, shallow depth of field, 4K ARRI Alexa cinematography, zero morphing, stable camera shape. Ambient sound: sharp camera drop clatter on marble, plastic cup rolling slightly, hushed shocked student gasps in the background.
```

### SHOT 02 — Gusion Menatap Dingin (Noda Kopi)
- **Mode Google Flow:** `Frames to Video` (9:16 Portrait)
- **Start Frame:** `google-flow/part-01/frames/S01_02_gusion_cold.png` *(Opsional Ingredient: `ING_GUSION_FRONT.png`)*

![S01_02_gusion_cold.png` *(Opsional Ingredient: `ING_GUSION_FRONT](- **Start Frame:** `frames/S01_02_gusion_cold.png` *(Opsional Ingredient: `ING_GUSION_FRONT.png`)*)
- **VO / Dialog (`[VO: GUSION]`):** *"Kalau nggak sanggup ganti rugi, lain kali jalan pakai mata."*
- **Prompt Google Flow (Copy-Paste):**
```text
A vertical 9:16 portrait live-action shot starting strictly from the first reference frame, maintaining identical actor face, sharp dark-brown hair, navy gold-trimmed blazer, silver stud earring, and exact coffee stain on his black t-shirt. Eye-level medium close-up, 50mm cinema lens, subtle slow push-in. Action: the handsome young East Asian man glances down briefly at the coffee stain on his chest, then raises his chin sharply, narrows his cold grey-blue eyes directly at the camera, and speaks calmly with arrogant restraint and natural lip movement. Sunlit cream marble university corridor with softly blurred onlookers. 100% photorealistic live-action Chinese campus drama, stable facial geometry, zero face drift, zero wardrobe change. Ambient sound: quiet tense hallway murmur, crisp indoor acoustics.
```

### SHOT 03 — Lesley Membalas Tajam
- **Mode Google Flow:** `Frames to Video` (9:16 Portrait)
- **Start Frame:** `google-flow/part-01/frames/S01_03_lesley_glare.png` *(Opsional Ingredient: `ING_LESLEY_FRONT.png`)*

![S01_03_lesley_glare.png` *(Opsional Ingredient: `ING_LESLEY_FRONT](- **Start Frame:** `frames/S01_03_lesley_glare.png` *(Opsional Ingredient: `ING_LESLEY_FRONT.png`)*)
- **VO / Dialog (`[VO: LESLEY]`):** *"Dan kalau punya uang sebanyak itu... tolong beli sedikit sopan santun."*
- **Prompt Google Flow (Copy-Paste):**
```text
A vertical 9:16 portrait live-action shot starting strictly from the first reference frame, preserving the exact actress face, long wavy crimson-red hair, slender black eyepatch strictly over her RIGHT eye, white collared shirt, beige knit vest, and vintage black DSLR camera strap. Eye-level medium close-up, 50mm lens, slow smooth push-in. Action: the young woman tightens her jaw, locks her sharp amber-brown left eye fiercely forward without flinching, and delivers a sharp defiant comeback with natural clear lip movement. Eyepatch remains strictly locked on her right eye throughout, zero eyepatch switching, zero face morphing, crisp sunlit university corridor background. Ambient sound: tense corridor silence with faint muffled student whispers.
```

---

## SCENE 2: KONTEKS KILAT — GERBANG KAMPUS & MISI LESLEY (`0:11 – 0:45`)

### SHOT 04 — Lesley di Gerbang Universitas Land of Dawn
- **Mode Google Flow:** `Frames to Video` (9:16 Portrait)
- **Start Frame:** `google-flow/part-01/frames/S02_01_lesley_gate.png`

![S02_01_lesley_gate](- **Start Frame:** `frames/S02_01_lesley_gate.png`)
- **VO (`[VO: NARATOR]` — MULUT KARAKTER TERTUTUP!):** *"Tiga puluh menit sebelumnya... ini adalah Universitas Land of Dawn. Kampus paling bergengsi yang biasanya hanya diisi anak-anak konglomerat. Dan gadis ini adalah Lesley Vance, satu dari sedikit mahasiswa yang masuk lewat jalur beasiswa penuh."*
- **Prompt Google Flow (Copy-Paste):**
```text
A vertical 9:16 portrait live-action shot starting strictly from the first reference frame, preserving the exact actress face, long wavy crimson-red hair, black eyepatch strictly on her RIGHT eye, white shirt, beige knit vest, navy skirt, and vintage black DSLR camera around her neck. Medium shot, 50mm cinema lens, slow smooth cinematic push-in. Action: she stands calmly with her mouth strictly closed in front of the towering marble university gate as a gentle morning breeze softly moves strands of her crimson hair and cherry blossom petals drift slowly through the golden sunlight; a luxury black sedan glides smoothly past in the blurred background. Mouth remains completely closed (narration voiceover only), zero talking motion, eyepatch locked on right eye, photorealistic 4K Chinese university drama. Ambient sound: gentle morning breeze, distant birdsong, soft passing car tires.
```

### SHOT 05 — Insert Layar HP Pesan dari Harley
- **Mode Google Flow:** `Frames to Video` (9:16 Portrait)
- **Start Frame:** `google-flow/part-01/frames/S02_02_harley_chat_phone.png`

![S02_02_harley_chat_phone](- **Start Frame:** `frames/S02_02_harley_chat_phone.png`)
- **VO (`[VO: LESLEY (BATIN)]` — efek echo tipis):** *"Tenang aja, Harley... Kakak pasti jaga beasiswa ini."*
- **Prompt Google Flow (Copy-Paste):**
```text
A vertical 9:16 portrait live-action close-up insert shot starting strictly from the first reference frame. Warm sunlit morning outdoors near blurred cherry blossoms. Action: the young woman's thumb moves gently along the side of the sleek black smartphone keeping the bright chat message from Harley clearly steady and legible as golden morning light reflects subtly across the glass screen. Anatomically accurate five fingers, ultra-stable screen text, zero flickering, shallow depth of field. Ambient sound: soft cheerful phone notification chime and gentle morning wind.
```

### SHOT 06 — Lesley Mendongak Menatap Gedung Kampus (Misi Ayah)
- **Mode Google Flow:** `Frames to Video` (9:16 Portrait)
- **Start Frame:** `google-flow/part-01/frames/S02_03_lesley_look_up.png`

![S02_03_lesley_look_up](- **Start Frame:** `frames/S02_03_lesley_look_up.png`)
- **VO (`[VO: LESLEY (BATIN)]` — MULUT TERTUTUP!):** *"Ayah... akhirnya aku sampai di tempat terakhir Ayah bekerja sebelum kecelakaan lima tahun lalu. Aku janji, aku akan cari tahu apa yang sebenarnya disembunyikan kampus ini."*
- **Prompt Google Flow (Copy-Paste):**
```text
A vertical 9:16 portrait live-action close-up starting strictly from the first reference frame, keeping identical actress face, long wavy crimson hair, and black eyepatch strictly on her RIGHT eye. 85mm cinema lens, slow emotional push-in. Action: starting with a soft quiet expression and mouth strictly closed, her amber-brown left eye slowly sharpens with deep solemn resolve as she tilts her chin slightly upward gazing at the towering university building bathed in golden morning light. Mouth stays completely closed throughout (internal monologue only), zero eyepatch drift, zero face morphing, photorealistic live-action C-Drama cinematography. Ambient sound: soft morning campus wind and faint distant bell chime.
```

---

## SCENE 3: ESKALASI — TABRAKAN & PENGHINAAN UANG (`0:45 – 1:32`)

### SHOT 07 — Lesley Panik Memungut Kamera Jatuh
- **Mode Google Flow:** `Frames to Video` (9:16 Portrait)
- **Start Frame:** `google-flow/part-01/frames/S03_01_lesley_panic_camera.png`

![S03_01_lesley_panic_camera](- **Start Frame:** `frames/S03_01_lesley_panic_camera.png`)
- **VO (`[VO: LESLEY]`):** *"Aduh! Maaf, aku beneran nggak sengaja... kameraku!"*
- **Prompt Google Flow (Copy-Paste):**
```text
A vertical 9:16 portrait live-action medium shot starting strictly from the first reference frame, keeping identical actress face, crimson hair, black eyepatch strictly on her RIGHT eye, white shirt, beige knit vest, and navy pleated skirt. Slight high-angle 50mm lens, subtle handheld camera urgency. Action: crouching beside the spilled iced coffee and scattered papers on the marble corridor floor, she carefully lifts her vintage black DSLR camera with both hands checking the lens anxiously, then looks up hurriedly and speaks apologetically with natural lip movement. Five accurate fingers on each hand, zero eyepatch switching, zero object morphing. Ambient sound: rustling papers, anxious quick breathing, busy campus hallway acoustics.
```

### SHOT 08 — Gusion Menyindir Sarkastik
- **Mode Google Flow:** `Frames to Video` (9:16 Portrait)
- **Start Frame:** `google-flow/part-01/frames/S01_02_gusion_cold.png`

![S01_02_gusion_cold](- **Start Frame:** `frames/S01_02_gusion_cold.png`)
- **VO (`[VO: GUSION]`):** *"Serius? Pagi-pagi udah ada aja yang cari perhatian."*
- **Prompt Google Flow (Copy-Paste):**
```text
A vertical 9:16 portrait live-action medium close-up starting strictly from the first reference frame, preserving Gusion's exact actor face, dark-brown hair, navy gold-trimmed blazer, and coffee stain on his black shirt. Static 50mm cinema lens. Action: he lets out a brief cold scoff, slightly shakes his head with condescending annoyance, and speaks sarcastically with natural subtle lip movement while watching students whisper behind him. Zero face morphing, stable lighting, photorealistic Chinese university drama. Ambient sound: subtle scoffing exhale and quiet corridor murmur.
```

### SHOT 09 — Gusion Menyodorkan Kipas Uang Kertas
- **Mode Google Flow:** `Frames to Video` (9:16 Portrait)
- **Start Frame:** `google-flow/part-01/frames/S03_03_gusion_money.png`

![S03_03_gusion_money](- **Start Frame:** `frames/S03_03_gusion_money.png`)
- **VO (`[VO: GUSION]`):** *"Oh... anak beasiswa. Pantesan buru-buru banget. Udah, ambil uang ini. Beli kamera baru yang lebih layak."*
- **Prompt Google Flow (Copy-Paste):**
```text
A vertical 9:16 portrait live-action medium close-up starting strictly from the first reference frame, maintaining exact actor face, dark-brown hair, navy gold-trimmed blazer, wristwatch, and fan of crisp banknotes in his hand. 50mm lens, slow steady push-in. Action: wearing a cold dismissive smirk, he extends the fanned banknotes slightly forward with arrogant ease while tilting his head condescendingly and speaking smoothly with natural lip movement. Five anatomically accurate fingers holding steady crisp banknotes, zero melting paper, zero face drift, sunlit marble corridor. Ambient sound: crisp paper money rustle and quiet tense hallway atmosphere.
```

### SHOT 10 — Lesley Membentak Tegas (Harga Diri)
- **Mode Google Flow:** `Frames to Video` (9:16 Portrait)
- **Start Frame:** `google-flow/part-01/frames/S01_03_lesley_glare.png`

![S01_03_lesley_glare](- **Start Frame:** `frames/S01_03_lesley_glare.png`)
- **VO (`[VO: LESLEY]`):** *"Simpan uangmu! Kamera ini peninggalan ayahku... nggak semua hal di dunia ini bisa kamu beli pakai isi dompetmu!"*
- **Prompt Google Flow (Copy-Paste):**
```text
A vertical 9:16 portrait live-action close-up starting strictly from the first reference frame, preserving exact actress face, wavy crimson hair, black eyepatch strictly on her RIGHT eye, white shirt, beige knit vest, and DSLR camera strap. 50mm lens, firm dramatic push-in. Action: her amber-brown left eye flashes with fierce hurt pride as she lifts her chin sharply and speaks passionately and forcefully with clear natural lip movement, refusing to be intimidated. Eyepatch stays locked strictly on her right eye, zero face morphing, crisp sunlight. Ambient sound: sharp defiant voice acoustics and stunned hushed gasps from nearby students.
```

### SHOT 11 — Reaksi Terdiam Kaget Gusion
- **Mode Google Flow:** `Frames to Video` (9:16 Portrait)
- **Start Frame:** `google-flow/part-01/frames/S03_05_gusion_surprised.png`

![S03_05_gusion_surprised](- **Start Frame:** `frames/S03_05_gusion_surprised.png`)
- **VO:** *(Jeda hening 2,5 detik — ekspresi mata berbicara!)*
- **Prompt Google Flow (Copy-Paste):**
```text
A vertical 9:16 portrait live-action tight close-up starting strictly from the first reference frame, maintaining exact actor face, dark-brown hair, silver ear stud, and navy gold-trimmed blazer. 85mm shallow depth of field, very slow push-in toward his cool grey-blue eyes. Action: standing completely silent with mouth strictly closed, his eyes widen just a fraction in genuine stunned surprise as his arrogant expression drops for a split second before he slowly composes himself. Zero talking motion, zero face drift, photorealistic Chinese campus drama. Ambient sound: sudden brief dramatic silence in the sunlit hallway.
```

---

## SCENE 4: MUNCULNYA CHOU & NAMA "PAXLEY" (`1:32 – 1:58`)

### SHOT 12 — Chou Masuk Ceria Melerai Suasana
- **Mode Google Flow:** `Frames to Video` (9:16 Portrait)
- **Start Frame:** `google-flow/part-01/frames/S04_01_chou_enter.png` *(Opsional Ingredient: `ING_CHOU_FRONT.png`)*

![S04_01_chou_enter.png` *(Opsional Ingredient: `ING_CHOU_FRONT](- **Start Frame:** `frames/S04_01_chou_enter.png` *(Opsional Ingredient: `ING_CHOU_FRONT.png`)*)
- **VO (`[VO: CHOU]`):** *"Waduh, waduh, santai dong Bro! Baru hari pertama ospek masa udah mau duel? ... Kenalin, aku Chou, sama-sama kaum beasiswa!"*
- **Prompt Google Flow (Copy-Paste):**
```text
A vertical 9:16 portrait live-action medium close-up starting strictly from the first reference frame, keeping identical athletic actor face, short spiky jet-black hair, unzipped yellow-and-black fabric sports track jacket over white t-shirt, holding the neat white paper folder. Eye-level 50mm lens, stable natural framing. Action: grinning warmly with upbeat friendly energy, he nods enthusiastically while offering the white folder forward helpfully and speaking cheerfully with animated natural lip movement. Five natural fingers, steady jacket colors, bright sunlit university corridor. Ambient sound: cheerful friendly footsteps, light paper rustle, lively campus corridor background.
```

### SHOT 13 — Lesley Tertegun Syok Mendengar Nama "Paxley"
- **Mode Google Flow:** `Frames to Video` (9:16 Portrait)
- **Start Frame:** `google-flow/part-01/frames/S04_02_lesley_shock_paxley.png`

![S04_02_lesley_shock_paxley](- **Start Frame:** `frames/S04_02_lesley_shock_paxley.png`)
- **VO (`[VO: LESLEY]`):** *"Tunggu... tadi kamu bilang nama belakangnya... Paxley?"*
- **Prompt Google Flow (Copy-Paste):**
```text
A vertical 9:16 portrait live-action tight close-up starting strictly from the first reference frame, preserving exact actress face, wavy crimson hair, black eyepatch strictly on her RIGHT eye, white shirt, beige knit vest, and DSLR camera strap. 85mm lens, fast subtle dramatic snap-zoom toward her amber-brown left eye. Action: her expression freezes in sudden stunned realization as her left eye sharpens intensely, parting her lips slightly to ask a quiet tense question. Eyepatch stays locked strictly on right eye, zero face warping, sunlit corridor background softly blurred. Ambient sound: sudden dramatic drop in background noise, quiet tense breath.
```

---

## SCENE 5: THE TURN & CLIFFHANGER — AULA OSPEK (`1:58 – 2:35`)

### SHOT 14 — Aamon Berwibawa di Podium Aula Besar
- **Mode Google Flow:** `Frames to Video` (9:16 Portrait)
- **Start Frame:** `google-flow/part-01/frames/S05_01_aamon_podium.png` *(Opsional Ingredient: `ING_AAMON_FRONT.png`)*

![S05_01_aamon_podium.png` *(Opsional Ingredient: `ING_AAMON_FRONT](- **Start Frame:** `frames/S05_01_aamon_podium.png` *(Opsional Ingredient: `ING_AAMON_FRONT.png`)*)
- **VO (`[VO: AAMON]` — PA Hall Reverb):** *"Selamat datang di Universitas Land of Dawn. Sebagai Ketua Yayasan Paxley, saya pastikan kampus ini hanya menerima mahasiswa terbaik."*
- **Prompt Google Flow (Copy-Paste):**
```text
A vertical 9:16 portrait live-action subtle low-angle medium close-up starting strictly from the first reference frame, keeping identical tall aristocratic actor face, swept-back dark ash-brown hair, midnight-blue three-piece suit, dark tie, and gleaming silver sword-shaped lapel pin strictly on his left suit collar. 50mm cinema lens, slow commanding push-in. Action: standing tall with hands resting steadily on the dark wooden podium behind the stage microphone, he sweeps a cold dignified gaze across the grand university auditorium and speaks slowly with calm commanding authority and natural measured lip movement. Silver sword pin remains crisp and gleaming on his left collar throughout, zero face drift, warm dramatic auditorium spotlights. Ambient sound: deep formal voice echoing subtly through grand auditorium speakers, quiet attentive crowd.
```

### SHOT 15 — Makro Pin Pedang Perak Aamon
- **Mode Google Flow:** `Frames to Video` (9:16 Portrait)
- **Start Frame:** `google-flow/part-01/frames/S05_02_pin_insert.png`

![S05_02_pin_insert](- **Start Frame:** `frames/S05_02_pin_insert.png`)
- **VO (`[VO: LESLEY (BATIN)]` + SFX Detak Jantung):** *"Pin pedang perak itu... sama persis dengan foto terakhir Ayah sebelum kecelakaan!"*
- **Prompt Google Flow (Copy-Paste):**
```text
A vertical 9:16 portrait live-action extreme macro close-up starting strictly from the first reference frame. 85mm macro lens, slow smooth dramatic push-in directly onto the gleaming silver sword-shaped metallic lapel pin pinned on the dark midnight-blue wool suit lapel. Action: as the camera glides closer, a sharp golden auditorium spotlight beam reflects and glints dramatically along the polished silver blade of the pin. Ultra-crisp wool weave texture, zero morphing, no hands, no face. Ambient sound: tense rhythmic heartbeat thumping slowly with a subtle eerie high-pitched shimmer.
```

### SHOT 16 — Senior Panitia Ospek Mengumumkan Pembekuan Beasiswa
- **Mode Google Flow:** `Frames to Video` (9:16 Portrait)
- **Start Frame:** `google-flow/part-01/frames/S05_03_senior_panitia_mic.png`

![S05_03_senior_panitia_mic](- **Start Frame:** `frames/S05_03_senior_panitia_mic.png`)
- **VO (`[VO: SENIOR PANITIA]` — PA Hall Reverb):** *"Perhatian! Sebelum acara dimulai, untuk mahasiswa baru bernama Lesley Vance, harap segera maju ke depan. Berkas beasiswamu... resmi dibekukan hari ini!"*
- **Prompt Google Flow (Copy-Paste):**
```text
A vertical 9:16 portrait live-action medium close-up starting strictly from the first reference frame, maintaining exact male senior committee officer face, neat dark hair, navy committee blazer, red lanyard, and red document folder held firmly at the auditorium podium microphone. 50mm lens, firm steady framing. Action: leaning slightly toward the podium microphone with a smug stern expression, he raises the red folder slightly and speaks loudly and sharply into the microphone with clear natural lip movement under bright auditorium stage lights. Five accurate fingers, zero face morphing. Ambient sound: brief microphone feedback pop, echoing auditorium PA voice, sudden wave of shocked whispers from the audience.
```

### SHOT 17 — Lesley Syok di Kursi Aula
- **Mode Google Flow:** `Frames to Video` (9:16 Portrait)
- **Start Frame:** `google-flow/part-01/frames/S05_04_lesley_shock_aula.png`

![S05_04_lesley_shock_aula](- **Start Frame:** `frames/S05_04_lesley_shock_aula.png`)
- **VO:** *(Penekanan kalimat *"resmi dibekukan hari ini!"* + reaksi syok Lesley)*
- **Prompt Google Flow (Copy-Paste):**
```text
A vertical 9:16 portrait live-action tight medium close-up starting strictly from the first reference frame, keeping identical actress face, wavy crimson hair, black eyepatch strictly on her RIGHT eye, white shirt, beige knit vest, and DSLR camera around her neck. 85mm cinema lens, dramatic slow push-in. Action: seated in the red velvet auditorium chair as blurred freshmen around her turn to stare, she freezes completely with mouth slightly parted in pale stunned disbelief, her amber-brown left eye widening in shock looking toward the bright stage. Eyepatch stays strictly on her right eye, zero talking motion, zero face drift. Ambient sound: roaring shocked murmurs of hundreds of students echoing inside the grand auditorium.
```

### SHOT 18 — Senyum Licik Alice (CLIFFHANGER!)
- **Mode Google Flow:** `Frames to Video` (9:16 Portrait)
- **Start Frame:** `google-flow/part-01/frames/S05_05_alice_smirk.png` *(Opsional Ingredient: `ING_ALICE_FRONT.png`)*

![S05_05_alice_smirk.png` *(Opsional Ingredient: `ING_ALICE_FRONT](- **Start Frame:** `frames/S05_05_alice_smirk.png` *(Opsional Ingredient: `ING_ALICE_FRONT.png`)*)
- **VO (`[VO: NARATOR]` — MULUT TERTUTUP!):** *"Baru satu jam menginjak kampus ini... siapa yang menjebak Lesley?!"* → **CUT TO BLACK: BERSAMBUNG KE PART 2...**
- **Prompt Google Flow (Copy-Paste):**
```text
A vertical 9:16 portrait live-action tight close-up starting strictly from the first reference frame, preserving identical glamorous actress face, glossy wavy black hair, burgundy lipstick, dark pearl earrings, and tailored crimson-and-black designer blazer. 85mm cinema lens, slow ominous push-in in dim dramatic auditorium spotlight. Action: keeping her mouth strictly closed, her intense dark eyes narrow subtly with cold amusement as the corner of her burgundy lips curves slowly upward into an unmistakable calculating manipulative smile. Zero talking motion (narrator cliffhanger voiceover only), zero face warping, zero teeth glitch, cinematic 4K Chinese drama finale framing. Ambient sound: deep ominous cinematic sub-bass boom fading into tense silence.
```
