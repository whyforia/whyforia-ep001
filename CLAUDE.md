# CLAUDE.md — Whyforia ep. 001 (AI 2027)

Regulile generale, vocea, uneltele și istoricul: `whyforia/whyforia-core`, `CLAUDE.md` (sursa de adevăr). Aici: deciziile episodului.

## 0. Episodul
| | |
|---|---|
| Titlu (ales de proprietar, 8 dec 2026) | **AI 2027: The Prediction They Couldn't Take Back** |
| Plan | `plans/ep001-ai2027-plan.md` |
| Fapte și surse | `research/ep001-facts.md` (S1–S8). **Sursele doar în descriere, nu pe ecran** (proprietarul, 8 dec 2026) |
| Script | `episodes/001-ai-2027.md` ← `sound/ep001/ep001_lines.json` |
| Vocea | Whyforia Narrator v1 (`voices/whyforia_narrator_v1.json`), `tts-lines.yml` |
| Durată țintă | ~11–13 min, scene ≤ 5 s, personaje mereu în mișcare, orientate în sensul mișcării |
| Thumbnail | după video, desen animat cu personajele lui |
| Acord | 8 dec 2026, 00:18: proprietarul a dat acceptul pentru producție completă + crearea canalului YouTube |

## Jurnal
| Data | Ce |
|---|---|
| 2026-12-08 | Repo pornit din `whyforia-core`; fișa de fapte; scriptul v1 (159 de replici, ~1.650 de cuvinte) |
| 2026-12-08 | Voce 169 replici (QA pe două modele), muzică originală (`sound/ep001/score.py`), mix 11:08 la -14 LUFS |
| 2026-12-08 | Grafică: 208 cadre, kit `kit27`; verificat pe foi de contact, corecturi în 3 runde; randarea finală 1080p: Release `ep001-render-6` |
| 2026-12-08 | Thumbnail-uri A/B/C în `thumbnails/ep001/` (de ales de proprietar); capitole în `episodes/publish/001-youtube.md`; subtitrare EN `episodes/publish/001-captions-en.srt` |
| 2026-12-08 | Canalul @whyforia creat și configurat; upload-ul așteaptă alegerea thumbnail-ului și data de publicare |
| 2026-12-08 | **Muzica refăcută (proprietarul, 09:23):** nu pe tot videoul, fără motivul cu clopot, fără două piese deodată. Acum 5 momente scurte și discrete (81 s din 668 s): începutul, Agent-4, „life has never been better”, finalul, ieșirea; ~-23 dB sub voce; 2 lovituri de bas. Verificare automată că momentele nu se suprapun |
| 2026-12-08 | **Upload pe YouTube:** video `p0fLOJFuXpw` (4K, Release `ep001-render-8`), **privat** deocamdată. Completat: titlu, descriere cu capitole + surse, 15 tag-uri, nu e pentru copii, fără promovare plătită, AI use = Yes, locuri/concepte automate oprite, Education + English (UK), playlist nou „Predictions, Checked: The Future Explained”, subtitrare EN, ecran de final (subscribe + playlist). Thumbnail ales: **F** („2035. NO PEOPLE.”), blocat până la verificarea canalului prin telefon (o face proprietarul). Rămân: thumbnail, cele 14 limbi (titlu/descriere din `episodes/publish/001-translations.json`, subtitrări din `episodes/publish/captions001/`), publicarea |
| 2026-12-08 | Cele 14 limbi puse în Studio (titlu + descriere + subtitrare, toate „Published”). Verificarea prin telefon a canalului: numărul proprietarului a atins limita YouTube (2 conturi/an) → thumbnail-ul F așteaptă alt număr sau alegerea proprietarului; videoul e încă privat |
| 2026-12-08 | **Ep. 001 PUBLICAT** (~17:00): canalul verificat prin telefon de proprietar → thumbnail F („2035. NO PEOPLE.”) pus, video `p0fLOJFuXpw` făcut **public**. https://youtu.be/p0fLOJFuXpw |
| 2026-12-08 | Thumbnail înlocuit cu **F5** (proprietarul, 17:12): banda de sus ca la F1 + „2035. NO PEOPLE.” într-un chenar mic, picioarele marionetei vizibile (`thumbnails/make_ep001_F_variants.py`) |
| 2026-12-09 | Analitice la ~27 h: 1,6k afișări, 151 vizualizări, CTR 3,0%, durata medie 4:47 (43%), 62% din Browse. După research pe videourile AI 2027 de succes (AI In Context 11,5M, BBC 11,7M, Species 5,2M, TheAIGRID): **thumbnail înlocuit cu M3** (proprietarul, 20:05): „IT BEGINS.” + „2027” pe roșu, cele 4 personaje afară, în oraș, seara, cu guri diferite, privind ochiul Agent-4, drone pe cer (`thumbnails/make_ep001_M3.py`; `kit27.Person.draw(mouth=…)`, opțional, doar pentru thumbnail-uri). De urmărit CTR-ul față de 3% |
| 2026-12-09 | **Test A/B de thumbnail pornit** (proprietarul, 20:09): M3 (4 personaje) vs **M4** (o singură față mare care țipă, circuite pe monolit; `thumbnails/make_ep001_M4.py`). YouTube împarte afișările și alege câștigătorul după timpul de vizionare |
