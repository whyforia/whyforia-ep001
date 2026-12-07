# CLAUDE.md — Whyforia (predare completă, 7 dec 2026)

Acesta e fișierul de context al canalului **Whyforia**. Orice sesiune Claude care deschide repo-ul îl citește primul.
**Regula de bază: după fiecare decizie nouă, actualizează acest fișier (secțiunea 2 și Jurnalul) și fă commit + push.**

Documentul are două părți:
- **Partea A — Whyforia:** ce s-a discutat, ce e decis, ce e făcut, ce urmează.
- **Partea B — Siphon Files:** tot ce s-a învățat și construit pe canalul-frate (unelte, grafică, voce, sunet, randare, YouTube Studio, costuri, licențe, capcane), cu drumul exact către fișierele din repo-urile `siphonfiles/*`, de unde se copiază.

---

# PARTEA A — WHYFORIA

## 1. Ce e Whyforia

Al doilea canal YouTube al proprietarului, **separat complet de Siphon Files**: explicații animate 2D, fără prezentator pe ecran, în limba engleză, în stilul canalului EverythingProfessor (desen plat, contur gros, culori pline, personaj simplu cu mimică exagerată, „Every X Explained”). Referința e doar de stil; personajele și desenele sunt ale noastre.

| | |
|---|---|
| Nume | **Whyforia** (acceptat de proprietar) |
| Handle YouTube dorit | `@whyforia` (liber la verificarea din 7 dec 2026; canale mici cu nume apropiat: Whyriad, Whyarium) |
| Canal YouTube | **încă necreat** (proprietarul a cerut ca Claude să-l creeze în YouTube Studio, cu avatar, banner, descriere, setări) |
| GitHub | organizația **`whyforia`**: `whyforia/whyforia-core` (unelte comune, repo-ul ăsta) și `whyforia/whyforia-ep001` (primul episod, gol) |
| Aplicația GitHub „Claude” | instalată pe organizația `whyforia`, toate repo-urile (7 dec 2026); push verificat |
| Limba conținutului | engleză |
| Limba de lucru cu proprietarul | **română** |
| Domeniu, mărci | neverificate încă |

## 2. Stadiu și decizii (se ține la zi)

| Data | Decizie / stadiu |
|---|---|
| 2026-11-30 | Research „canale care cresc repede” (`siphon-core/research/fast-growing-channels-2026-11.md`): formate pe care le putem produce cu motorul 2D + voce, fără prezentator: geografie explicată și „Every level of X explained”. Nicio decizie |
| 2026-12-06 | Ideea inițială a proprietarului: canal „How it works?” doar în desen animat (cum merge un calculator cuantic, o mașină, cum se face un avion), pe orice domeniu (istorie, geografie, informatică, aeronautică, inginerie). A întrebat și de realism 3D la nivel Animagraffs și de modele 3D proprii de vândut pe CGTrader: rămas la stadiu de idee, fără plan |
| 2026-12-06 | Cerințe: **personaj-marionetă 2D refolosibil** și **voce nouă de narator american**, făcută în ZONOS3 Voice Studio, **nu vocea lui Thomas** |
| 2026-12-06 | Research dedicat: `siphon-core/research/second-channel-research-2026-12.md` (rezumat în secțiunea 4) |
| 2026-12-06 | Vocea: primele 3 candidate (vesele, „Happy ×4”) **respinse**. Proprietarul vrea **narator calm de documentar, bărbat matur (40+), american**. Își alege singur vocea în Voice Studio. **Nealeasă încă** |
| 2026-12-06 | A oscilat (animațiile pe Siphon Files cu vocea lui Thomas vs. canal nou); seara a revenit: formatul EverythingProfessor (psihologie / curiozitate, „Every X Explained”) se potrivește unui canal separat, nu Siphon Files |
| 2026-12-07 | **Decizie: pornim Whyforia.** Întâi spațiu separat pe GitHub, apoi canalul. Proprietarul a creat organizația și cele două repo-uri; Claude a instalat aplicația și a împins primul commit |
| 2026-12-07 | Acest document de predare scris, ca discuția să continue într-o sesiune nouă |

## 3. Ce urmează (în ordine)

1. **Două decizii de la proprietar** (singurele lucruri de întrebat):
   - **direcția de pornire** (secțiunea 4.5): „Your Life as Every Rank/Level of X” cu personaj animat (recomandarea din research) sau „Every X Explained” pe minte și curiozități (cererea cea mai mare, cel mai aglomerat) sau „How it works” (ideea lui inițială);
   - **vocea naratorului**: ce voce a ales în Voice Studio. Fără ea se poate lucra la tot restul.
2. **Populează `whyforia-core`** din repo-urile Siphon Files (lista exactă în secțiunea 12): motorul `engine.py`, kitul `toon.py`, marioneta, uneltele de voce/ASR/LanguageTool, sunetul, subtitrările, workflow-urile. **Nimic din conținutul Siphon Files** (fără Thomas, fără scripturi, fără brand) și **nicio dată personală a proprietarului**.
3. **Identitate vizuală din cod** (PIL / Cairo, pe CPU): avatar 800x800, banner 2560x1440 cu textul în zona sigură 1546x423, watermark 150x150, stil de thumbnail. Modele: `siphon-core/brand/make_banner.py`, `siphon-ep010/thumbnails/make_ep010_v3.py`.
4. **Canalul în YouTube Studio** (Chrome cu extensia Claude): creare ca brand account separat, handle `@whyforia`, descriere, cuvinte-cheie, țară, limbă, avatar, banner, watermark, playlist. Parolele, codurile de verificare și verificarea prin telefon rămân la proprietar.
5. **Vocea**: după alegere, referință de 45–60 s + amprentă (`model.embed_speaker`), ca la `siphon-core/presenter/siphon_narrator_v1_embedding.pt`; apoi generare pe CPU în Actions.
6. **Episodul 001** în `whyforia/whyforia-ep001`, după procesul din secțiunea 11.

## 4. Research-ul pentru al doilea canal (măsurat pe YouTube, 30 nov și 6 dec 2026)

Fișierele complete: `siphon-core/research/second-channel-research-2026-12.md`, `fast-growing-channels-2026-11.md`, `documentary-channels-2026-12.md`, `title-psychology.md`, `retention-psychology.md`, `suspense-storytelling.md`. De copiat în `whyforia-core/research/`.

### 4.1 Cererea pe formate
| Format | Exemple (canal, vizualizări) |
|---|---|
| „Every X Explained” | Every Way You Can Be Fossilized (Dumb Doggo) 10,9M · How Every Infamous Dictator Died (Scribble Scholar) 10,6M · Every Reality Glitch You Can't Explain (Brainosophy) 8,0M în 6 luni · Every Mental Disorder (EverythingProfessor) 6,7M · Every Feeling You Can't Name (Brainosophy) 5,0M · Every Sleeping Position (EverythingProfessor) 4,2M · Every Tornado Type (Disasters Explained) 3,7M într-o lună |
| „Every Level of X” | Every Level of Hell (Paint Explainer) 7,4M · Levels of Wealth (Casually Explained) 13,5M · Every Level of Intelligence (Plain & Paint) 2,6M · Every Level of Dreaming (Decoded Minds) 4,5M în 4 săptămâni |
| „Your Life as Every Rank” | Mexican Cartel (The Life Outline) 7,7M · MS-13 3,8M · Italian Mafia (Hypothetically) 3,0M · CIA Black Ops (POV Tales) 2,8M · Illuminati 2,2M · Yakuza 1,9M · Samurai 1,3M · Ant Colony 1,0M · Dark Web Hacker 0,7M |
| „Psychology of people who…” | Gen X (Big Brain Explains) 6,1M · Discipline (PsychToons) 5,7M · People Who Love Staying Home 3,2M |
| Geografie explicată | Geography Unmapped (creat 3 nov 2026, 8 videouri): un video de 534k în 3 săpt.; Lie of the Land 133k; Land & Consequence 236k |

### 4.2 Canalele și viteza de creștere
| Canal | Abonați | Videouri | Vizualizări | Cont creat |
|---|---|---|---|---|
| The Paint Explainer | 2,02M | 173 | 331M | iul 2023 |
| EverythingProfessor | 724k | 111 | 64,5M | ian 2025 |
| Simple Paint | 557k | 147 | 128M | 2017 |
| Hypothetically | 344k | 42 | 32,9M | oct 2023 |
| PsychToons | 245k | 157 | 32,3M | 2015 |
| The Life Outline | 92,5k | 16 | 13,0M | ian 2026 |
| Urban Planner Explained | 61,2k | 64 | 7,03M | iul 2025 |
| Brainosophy | 57,4k | 3 | 14,1M | apr 2026 |
| Decoded Minds | 57,3k | 65 | 15,0M | 2023 |
| Plain & Paint | 46,5k | 12 | 5,6M | feb 2025 |
| W.I.S.E (omuleți desenați) | 14,5k | 64 | 1,56M | mai 2026 |

Copii eșuate: VisiFact (0,8k–7k pe video), The Smart Bro 2,6k, Say it clearly 568, o clonă Paint Explainer cu 219.

### 4.3 Concluzii
- Formatul e **dominat de hituri**: un canal nou poate prinde (Brainosophy: 3 videouri → 57k abonați), dar majoritatea copiilor rămân la sute de vizualizări. Diferența o fac **subiectul și thumbnail-ul**, nu volumul.
- Același titlu („Every Level of Wealth Explained”) merge de la 52 la 152k vizualizări: titlul singur nu ajunge.
- Forma la persoana a doua („Your Life as…”, „How X Treats You at Every Level”) apare în videourile cele mai mari.
- Temele cu stare negativă fără miză (singurătate, sărăcie) nu prind.
- Abonații vin încet: ~1 abonat la 200–300 de vizualizări.
- Subiecte de masă, nu de nișă.

### 4.4 Riscul principal: politica YouTube „inauthentic content”
- 15 iul 2025: „repetitious content” devine „inauthentic content” (producție în masă, șablon cu variație mică).
- Ian 2026: 16 canale cu 35M abonați închise. Iul 2026: trei categorii nemonetizabile (generic/repetitiv/șablon; „unsatisfying or off-putting”; persoane AI pe teme sensibile: sănătate, finanțe, juridic).
- The Paint Explainer (liderul formatului) a fost semnalat în noiembrie 2026 și s-a rezolvat după ~o săptămână; și-a pus în descriere că desenele le face un om.
- **Apărarea noastră:** desen și animație proprii, diferite de la video la video; scenariu verificat cu surse; fără slideshow de imagini AI; fără 5 videouri pe săptămână la început; psihologia/sănătatea mintală sunt teme sensibile, tratate cu grijă.
- RPM: cifrele publice sunt din bloguri de marketing, nemăsurate; nu se folosesc la decizii.

### 4.5 Unghiuri posibile (de ales de proprietar)
1. **„Your Life as Every Rank/Level of X” cu un personaj animat** (recomandat în research): cerere verificată, intrați noi care cresc cu puține videouri, subiecte nesfârșite (organizații, istorie, profesii, animale). Un personaj care „trăiește” fiecare treaptă = mișcare reală, deci diferențiere și apărare la „șablon”. Se potrivește cu marionetele deja făcute.
2. **„Every X Explained” — mintea și corpul** (vise, sentimente, somn): cererea cea mai mare, cel mai aglomerat, aproape de teme sensibile. Numele „Whyforia” se potrivește cel mai bine aici.
3. **„Every Level of X” — curiozități întunecate** (iad, inteligență, bogăție, dark web): cerere mare, dominat de Paint Explainer.
4. **„How it works”** (ideea inițială: calculator cuantic, mașină, avion): Exploded Works face asta în 3D (15,7k abonați, 19 videouri, 2,61M); în 2D nu am măsurat cererea.

## 5. Vocea Whyforia (de stabilit)

- Unealta: **Zyphra ZONOS3-Mini** (Apache-2.0), Voice Studio din Space-ul `huggingface.co/spaces/Zyphra/ZONOS3-Mini` (direct: `zyphra-zonos3-mini.hf.space`). În Voice Studio: **oprește „Auto”** (altfel randează și consumă cotă la fiecare mișcare de slider); sliderele au scări diferite; pentru un accent, pornește de la o voce de bază cu acel accent.
- Candidate respinse (prea vesele): `siphon-core/voices/explainer/` — `v1_wyatt_warm.wav` (Wyatt en American M 1), `v2_jett_young.wav`, `v3_savannah_warm.wav`, cu setările în `README.md` de acolo.
- Ținta: bărbat american, 40+, calm, de documentar. Punct de plecare util: setările lui Thomas (secțiunea 8.1) cu o voce de bază americană și Mood „Calm ×4”.
- După alegere: fișierul de referință în `whyforia-core/voices/`, amprenta `.pt`, apoi totul pe CPU în GitHub Actions ($0).

## 6. Ce există deja și se refolosește direct (din ep. 010 Siphon Files, „The Wrong Number”)

Ep. 010 a fost făcut exact în stilul dorit pentru Whyforia: desen animat 2D plat, marionete desenate în cod, culori vii, nimic static peste 1 s, fără imagini AI, doar voce. E **modelul de producție** pentru Whyforia. Publicat ca `KmxzSRiAUmo` (programat 10 dec 2026).

- **`siphon-ep010/graphics/motion/toon.py`** — kitul „toon” (≈1.500 de linii, Cairo): paletă vie (INK #1B1A2E, CREAM #FFF6E5, CORAL, YELLOW #FFD23F, MINT #3DDC97, BLUE #3A86FF…), `class Puppet` (mai multe personaje dintr-un singur schelet: formă de cap, păr, haine, accesorii; brațele trec în fața capului când mâna e ridicată; recuzită în mână; mers, clipit, respirație, vorbit procedurale), `class Track` (chei de animație cu anticipare și depășire `inout_back`, decalaj între părți: mâna stângă 0,05 s, dreapta 0,07 s, capul 0,10 s, privirea 0,04 s), `camera()` cu legănare, `caption()`, `source()`, fundaluri mereu în mișcare (`sky`, `clouds`, `hills`, `sun`, `stars`, `confetti`, `wallpaper`, `window`, `city`), recuzită (`phone` cu `chat_screen`, `laptop` cu `trade_screen`, `sofa`, `lamp`, `dog`, `shop`, `house`, `car`, `plane`, `palm`, `coin`, `bill`, `arrow`, `stamp`, `big_number`).
- **`siphon-ep010/graphics/motion/scenes_pb1.py`, `scenes_pb2.py`** — 91 de scene unice + 8 cartoane de capitol; **`ep010.py`** — montajul, cu `check()` care oprește randarea la scene sub 1 s, goluri, suprapuneri, design-uri repetate.
- **`siphon-ep010/graphics/motion/engine.py`** — motorul (pycairo + ffmpeg), temele (`SIPHON_THEME`, aici `ep010pb`; `backdrop_toon`), `render()` pe segmente de 10 s în paralel, `still()`.
- **`siphon-core/graphics/puppet/`** — prima marionetă refolosibilă: `puppet.py` (personaj din JSON, `characters/round_orange.json`), `physics.py` (Pymunk, MIT: obiecte care cad și ricoșează din personaj), `demo_coins.py`, workflow `puppet-demo.yml`. `toon.py` e versiunea 2, mai bună.
- **Personajul B** (ales pentru varianta cuantică, apoi abandonată): cap perfect rotund, piele portocaliu-cald, ochi ovali albi mari, sprâncene groase, gură largă, fără păr, pulover bleumarin, brațe și picioare negre „de cauciuc”: `siphon-ep010/illustrations/ep010/characters/char_B_round_orange.png` și `_archive_quantum/`. Poate fi punct de plecare pentru mascota Whyforia (de confirmat cu proprietarul).
- **3D de probă** (Blender 4.2 headless pe Actions, ~1 s/cadru 1080p pe CPU): `siphon-ep010/blender/ep010/` (`toon3d.py`, `cast.py`, `ben_common.py`, `scene_c5.py`), workflow `blender.yml`, gura cu Rhubarb Lip Sync (`rhubarb.yml`). Concluzie: corp din piese rigide, mișcare scrisă din cod; direcția recomandată a rămas **2D îmbunătățit**.
- **Varianta cuantică arhivată** (39 de ilustrații Z-Image în stil desen plat, ~30 de grafice explicative: monedă care se învârte, biți, unde, termometru, qubiți): `siphon-ep010/_archive_quantum/` și `HANDOFF-ep010.md`. Bun model pentru un episod „How it works”.

### Reguli de animație învățate (obligatorii)
- **Orice obiect care se deplasează are fața în sensul mișcării** (mașină, câine, avion, personaj); dacă se întoarce, se întoarce și desenul.
- Nimic static peste 1 s; fundalurile se mișcă mereu.
- Subtitrările de pe ecran și eticheta de sursă stau **în afara** mișcării de cameră.
- Thumbnail-urile se desenează **din cod, cu marionetele episodului**; fundalurile Z-Image pentru thumbnail au fost respinse.
- Orice desen cu `arc()` pornește cu `ctx.new_path()` (altfel apare o linie rătăcită din „current point”-ul textului).
- `pop()` nu are voie să dea scară 0.
- **Fredoka** (fontul de desen animat, OFL) nu are glifele ≈ ≤ → — ₿ și cifre superscript: folosește „~”, „UP TO”, „vs”, „·”. Se descarcă în runner cu curl din `google/fonts`; e și în `siphon-ep010/fonts/Fredoka.ttf`.
- În sesiunea Claude nu există pycairo: structura se testează cu un modul `cairo.py` fals (`PYTHONPATH=/tmp/fake`), iar imaginea reală doar prin workflow cu `stills="t1 t2 …"`.

---

# PARTEA B — SIPHON FILES (tot ce se știe, ca sursă de inspirație)

## 7. Canalul și repo-urile

**Siphon Files** — canal YouTube în engleză, documentar/investigație despre escrocherii, furturi și fraude („where the money went”); din 6 dec 2026 crypto e doar unul dintre subiecte. Prezentator: **Thomas Archer**, personaj AI inventat (față + voce sintetice), britanic, ~44 de ani. Canal `@siphonfiles`, Channel ID `UC_w7oZaLq8wq3absfPkBu2g`, brand account separat, creat 20 nov 2026. Playlist `PLEnuhe2RTLmg` („Scams & Heists, Investigated | Siphon Files”).

Organizația GitHub **`siphonfiles`**. O sesiune nouă atașează repo-urile cu unealta `add_repo` (aplicația Claude e instalată pe organizație), apoi le clonează.

| Repo | Ce conține |
|---|---|
| `siphonfiles/siphon-core` | uneltele comune: `graphics/motion/` (engine, scenes), `graphics/puppet/`, `presenter/` (portret, referințe, voce, amprentă), `voices/explainer/`, `sound/`, `scripts/`, `brand/`, `fonts/`, `kaggle/`, `research/`, `.github/workflows/`, **`CLAUDE.md`** (regulile generale + jurnalul complet de decizii), **`PIPELINE-episod-nou.md`** (procesul pas cu pas, 16 secțiuni), `HANDOFF-ep001.md`, `HANDOFF-ep003-coldcard.md`, `REVIEW.md`, `README.md` |
| `siphon-ep001` | Drift — publicat 23 nov 2026, `kOfkyFjkzPY`; conține și pachetul DaVinci Resolve |
| `siphon-ep002` | Bitget — publicat 28 nov 2026, `3XH8W7ur_dc` (linkul nu se accesează, doar se citează); aici e garda `check_no_flash` |
| `siphon-ep003` | Coldcard — publicat 4 dec 2026, `TL-x-ZXQwsc`; `scripts/screen_content.py` |
| `siphon-ep004` | Ledger (implantul) — `SHmu_b3oLVw`, programat 14 dec 2026, 18:00; registrul cotei HF `quota/hf_ledger.md` |
| `siphon-ep005` | crash-ul din 10 oct 2025 — `cVjHi7edHbQ`, programat 21 dec 2026, 18:00 |
| `siphon-ep006` | spaima AI-criptografie / Bitcoin $41K — publicat 5 dec 2026, `pm1Y1YxTjHs`; Short `zWd6P2elUkM`; primul pipeline Blender |
| `siphon-ep007` | vânzătorii forțați — `bbvpjuFLMSA`, programat 7 dec 2026, 18:00; fără Thomas |
| `siphon-ep008` | „Billions Stolen. Bitcoin Never Broke.” — **în producție**, cu Thomas (15 clipuri 720p, 3 pe zi din cota gratuită: 6 dec i1–i3 făcute; 7 dec a11, a12, b10; 8 dec c6, d1, d7; 9 dec e1, e4, e11; 10 dec f1, f7, g8) + 9 scene Blender |
| `siphon-ep009` | nu am informații în sesiunea asta |
| `siphon-ep010` | „The Wrong Number” (pig butchering), desen animat 2D — `KmxzSRiAUmo`, programat 10 dec 2026, 18:00; **modelul pentru Whyforia** |

Fiecare repo de episod are în `CLAUDE.md` secțiunea 0 (deciziile episodului) + copia regulilor generale. Branch-uri: `main` (cod), `renders` (sunet final, cadre, rapoarte, ilustrații generate), `voice-tests` (vocile). Randările finale sunt în **Releases** (`epNNN-render-N`).

## 8. Tehnologii și arhitectură

Principiu: **nimic nu depinde de calculatorul proprietarului; cost de rulare aproape zero.** Tot ce se poate face pe CPU rulează în **GitHub Actions** (workflow-uri doar `workflow_dispatch`/`push`, niciodată `pull_request`). GPU doar pe Hugging Face ZeroGPU (cota PRO a proprietarului, 40 min/zi), și doar pentru ce intră efectiv în episod.

### 8.1 Vocea
- **ZONOS3-Mini** pe CPU în Actions (`tts-lines.yml` + `scripts/tts_lines.py`), factor de timp real ~0,9; un episod de 10 min ≈ 10 min de CPU, $0. Vocea vine din amprenta clonată (`embed_speaker`, vector 192-d); pachetul `Zyphra/ZONOS3-Mini-hf` nu are controalele de „steering” din Voice Studio; viteza se reglează cu `speaking_rate`.
- Vocea lui Thomas („Siphon Narrator v1”), ca model de setări în Voice Studio: bază Rupert en British M 1; ~44 ani; Pitch -0.5; Intonation +0.4; Room +5.9; Pace maxim; Read↔chatty +0.7; Liveliness +1.0; Mood Calm ×4. Măsurat: ~96 Hz, ~196 cuvinte/min.
- Scris pentru ureche: propoziții scurte, contracții; cifre, date, tickere scrise în cuvinte. Replicile sunt într-un JSON (`sound/epNNN/epNNN_lines.json`), generate pe părți în paralel.
- **Capcane ZONOS:** o replică terminată în „—” sau „…” își pierde ultimul cuvânt → se generează cu punct. Nume greșite frecvent („Siphon” → „Cifen”, „Bitget”, „qubits” → „core bits”, „CISA”): seed-uri noi, scriere pe silabe („cue-bits”), sau reformulare. La lipituri de cuvinte: ia fraza întreagă din aceeași replică și taie în liniște.
- **Verificare:** LanguageTool en-GB (`scripts/lt_check.py`, `lt-check.yml`, Java 17; `language_tool_python` 3.x a redenumit `errorLength`/`ruleId` în `error_length`/`rule_id`) pe replici și pe toate textele de pe ecran; **ASR pe mixul final cu două modele** (faster-whisper `large-v3` și `medium.en`; `scripts/cut_mix_lines.py`, `asr-mix.yml`). Problemă reală = ambele aud același cuvânt greșit sau un nume e greșit; omofonele și cifrele scrise altfel nu contează.

### 8.2 Sunetul (totul sintetizat în cod, $0)
- `sound/episode_mix.py` (planul pe episod, stems, master **-14 LUFS**, vârf ≤ -1,5 dBTP; scrie `*.timeline.json`, pe care se sincronizează grafica), `sound/heist_design.py`, `heist_tracks.py` (piese proprii: `vault_run`, `memory_piano`, `spy_wire`, **`curious_pluck`** = marimba + pizzicato, 100 BPM, făcută pentru explicații animate), `sting_design.py`, `teaser_mix.py`, `sfx_layer.py` (whoosh, pop, tastatură, notificare).
- Reguli: muzica doar în teaser și în momentele-cheie, nu fundal continuu; intră lin (~3 s) și iese lin (~4–5 s), niciodată tăiată; sub explicații la ~-17 dB; lovituri de bas pe tăieturile din teaser. Varianta ambientală a fost respinsă („sună a înmormântare”).
- Stable Audio Open Small pe CPU pentru efecte (`sfx-gen.yml`): salvează cu `soundfile`, taie `sample_size` la lungimea efectului.

### 8.3 Grafica din cod
- **Motor propriu Python + Cairo + ffmpeg** (`graphics/motion/engine.py`), ales în locul HyperFrames/Remotion: merge fără Chrome și fără internet. Scenele sunt funcții `(ctx, t, d)` puse pe cronologia sunetului; randare pe segmente de 10 s per nucleu, H.264 10-bit, BT.709; fundal niciodată aproape negru (face benzi la compresie).
- Fiecare episod are tema lui (`SIPHON_THEME=epNNN`: culoare de fundal, un accent, motiv de fundal, 3 fonturi OFL) și fișierele `epNNN.py` + `scenes_epNNN.py`.
- Stilul „documentar ilustrat” (Siphon Files clasic): ilustrații **Z-Image-Turbo** (2048x1152, 8 pași, ~13 s de cotă/imagine) animate pe CPU cu **parallax 2.5D** din hartă de adâncime (**Depth Anything V2 Small**, `depth-maps.yml`), ceață, raze, lumini care pâlpâie, ninsoare (`scenes.py`, scena `illus`). Pentru Whyforia contează mai puțin; se folosește kitul `toon.py`.
- **Blender 4.2 headless** pe Actions pentru scene 3D (`blender.yml`, `blender/lib.py`), gratis.

### 8.4 Thomas pe ecran (nu se aplică la Whyforia, dar e bine de știut)
- **LongCat-Video-Avatar 1.6** (MIT) prin Space-ul public `victor/LongCat-Video-Avatar-1.6`, din Actions (`longcat-batch.yml`, `scripts/longcat_clip.py`, `gradio_client` cu `token=`). Doar 720p, „DBCache faster”; un clip de 5 s ≈ 10,7 min de cotă ≈ $1,07 dacă e plătit; limită de 240 s GPU pe cerere. Ținută nouă la fiecare episod (Z-Image + Qwen-Image-Edit-2511). Thomas apare doar în video, niciodată ca poză.
- Kaggle (GPU gratuit): LongCat nu merge pe T4; LivePortrait e oprit de Kaggle; au mers LatentSync 1.5 (resincronizare de buze) și Real-ESRGAN.

### 8.5 Randarea și livrarea
- `render-epNNN.yml`: `scale=1` → 1080p + previzualizare 720p; `scale=2` → 4K; `stills="10 95 300"` → doar cadre pe branch-ul `renders`. Joburi CPU în paralel → concat + sunet → **Release** `epNNN-render-N`. O sesiune Claude nu poate crea Release-uri sau tag-uri (403); workflow-ul poate. Release-ul se citește cu `gh api repos/<org>/<repo>/releases/tags/<tag>`.
- Pe repo **privat** minutele Actions se numără (2.000/lună pe organizație); pe repo **public** runner-ele standard sunt gratuite, dar tot conținutul e vizibil: niciodată secrete sau date personale în fișiere ori loguri. De decis pentru `whyforia/*`.
- Media mare nu intră în git: Release-uri sau branch-ul `renders`.
- 4K doar cu acordul proprietarului. Videoul mare îl alege proprietarul în fereastra de upload (extensia Chrome urcă fișiere de maximum 3,8 MB, din directorul sesiunii).

### 8.6 Subtitrări și traduceri
- EN din cronologia vocii: `scripts/make_captions_ep010.py` → `episodes/publish/010-captions-en.srt`.
- 14 limbi (ro, es, pt-BR, de, fr, it, pl, tr, ru, id, vi, hi, ja, ko): un fișier `<limbă>.txt` cu o linie per replică → `scripts/build_captions_ep010.py` → `.srt` (verifică număr de linii, cifre, nume, caractere/secundă). Titluri traduse în `episodes/publish/010-titles.md`. Traducerile nu sunt verificate de vorbitori nativi.

## 9. YouTube Studio (cum se lucrează din Chrome)

- Setări la fiecare upload: titlu, descriere cu capitole și surse, tag-uri, thumbnail, playlist, **„AI use = Yes”** (altered or synthetic content), fără promovare plătită, nu e pentru copii, limba English (UK la Siphon; pentru Whyforia probabil English US), categoria Education, locuri și concepte automate oprite, ecran de final (subscribe + „Best for viewer”), subtitrarea EN din fișierul nostru (draftul din Studio e cel automat: se înlocuiește), apoi limbile.
- **Fluxul de limbi:** Languages › Add language › alegi limba (lista nu se filtrează prin tastare; se dă click pe elementul `tp-yt-paper-item` din DOM) › titlu › Manual subtitles „Add” › Save changes › Upload file › „With timing” (input de fișier ascuns, găsit cu `find`) › Publish.
- Escape în asistentul de upload închide dialogul (rămâne draft).
- Thumbnail propriu și programarea cer verificarea canalului prin telefon (o face proprietarul); linkurile din descriere care se pot accesa și Test & Compare cer „advanced features” (verificare video sau ~2 luni de istoric).
- Dublajul automat YouTube a fost abandonat (pistă germană prea rapidă).
- Competiția și cererea se măsoară din Chrome: pagina de căutare YouTube + `window.ytInitialData`; sugestiile de căutare: `fetch('https://suggestqueries-clients6.youtube.com/complete/search?client=youtube&ds=yt&q=…')` de pe o pagină youtube.com.

## 10. Lecții de piață de pe Siphon Files (de aplicat din prima la Whyforia)

- **Concurență mică = cerere mică.** Primele subiecte (Drift, Bitget, Coldcard) au fost alese pentru concurența mică și au făcut zeci de vizualizări. Prag de cerere: subiectul intră în finală doar dacă 2–3 videouri de la canale diferite au peste 200k vizualizări pe el.
- **YouTube nu recomandă canalul**, deci videoul trebuie găsit din căutare: titlul se construiește din sugestiile de căutare, iar prima pagină pentru fiecare expresie se încadrează ca *blocată* (doar canale mari), *fără volum* (canale mici cu zeci de vizualizări) sau *câștigabilă* (canale mici cu vizualizări mari). Expresia căutată stă la începutul titlului, în primele rânduri ale descrierii, în capitole și e rostită în primele 30 s.
- Date reale (6 dec 2026): videoul de actualitate „Bitcoin Crash to $41K” a avut de 3× mai multe afișări decât orice episod și cea mai bună retenție (51%), dar CTR 1,7%: punctul slab e thumbnail-ul/titlul.
- **Titluri** (`title-psychology.md`): afirmație, nu întrebare (întrebările ≈ 0,82×); 5–8 cuvinte; un singur gol precis de curiozitate; un cuvânt de pierdere ajută; fără „this/these”; textul de pe thumbnail are 3–5 cuvinte și completează titlul, nu-l repetă.
- **Retenție** (`retention-psychology.md`, `suspense-storytelling.md`): primele 30 s confirmă exact titlul și thumbnail-ul; rezultatul la început, apoi „cum s-a ajuns aici”; un gol de informație mic per secțiune, închis mereu; relansare la 60–90 s; scene concrete; maximum 2–3 cifre rostite pe secțiune; „dar / așa că” între scene; un om de care să-ți pese; finalul revine la prima imagine; zero promisiuni neplătite.
- Durata: peste 8 minute (prag de mid-roll); la ep. 010, 8:45 a fost acceptat fără umplutură.
- Canalele mari de documentar (fern, Coffeezilla, Crumb): mărimea subiectului decide; un om în centru, în titlu; titluri fără jargon.

## 11. Procesul unui episod (din `siphon-core/PIPELINE-episod-nou.md`, adaptat pentru animație fără prezentator)

1. **Subiect**: research de cerere măsurat pe YouTube (pragul de mai sus) + titlul din căutare.
2. **Fișa de fapte** (`research/epNNN-facts.md`) cu surse numerotate S1…Sn; doar surse primare; unde faptul e în mișcare, replica spune „as of the date this video was made”.
3. **Scriptul** (`episodes/NNN-slug.md`), ~1.300–1.450 de cuvinte pentru 9–10 min, pe replici scurte cu id (a1, a2…); verificat cu LanguageTool; **nu așteaptă aprobarea proprietarului**.
4. **Vocea** pe CPU, ASR în buclă pe două modele, refaceri punctuale.
5. **Mixul** → `renders:audio/epNNN_audio.m4a` + cronologia `epNNN_full.timeline.json`.
6. **Grafica**: tema episodului, `scenes_*.py`, `epNNN.py` cu `check()`; fiecare scenă unică; cartonul apare exact pe cuvintele lui și stă cât se vorbește despre el.
7. **Randare 1080p** → verificare pe foi de contact, scenă cu scenă, cu corecturi în buclă fără aprobare (fără flash-uri sub 1 s, repetări, texte tăiate, glife lipsă, ecrane goale).
8. **Link 720p** din Release pentru telefon → titlu (3–5 propuneri, una recomandată) → thumbnail-uri din cod → descriere cu capitole și surse → subtitrări EN + 14 limbi.
9. **4K cu acord** → upload și programare în Studio.
10. **CLAUDE.md** la zi după fiecare pas, commit + push.

## 12. Ce se copiază în `whyforia-core` (lista de pornire)

| Din | Ce | Observații |
|---|---|---|
| `siphon-ep010/graphics/motion/` | `engine.py`, `toon.py`; `scenes_pb1.py`, `scenes_pb2.py`, `ep010.py` ca model în `_model_ep010/` | redenumește variabilele `SIPHON_*` în `WHY_*`; scoate temele și marca Siphon din engine (`siphon_mark`) |
| `siphon-core/graphics/puppet/` | tot | opțional, `toon.py` îl înlocuiește |
| `siphon-ep010/scripts/` | `tts_lines.py`, `asr_check.py`, `cut_mix_lines.py`, `lt_check.py`, `make_captions_ep010.py`, `build_captions_ep010.py`, `sfx_gen.py` | |
| `siphon-ep010/sound/` | `episode_mix.py`, `heist_design.py`, `heist_tracks.py` (pentru `curious_pluck`), `sfx_layer.py`, `sting_design.py`, `ep010/ep010_mix.py` ca model | fără piesele-semnătură Siphon ca identitate; Whyforia își face semnătura ei |
| `siphon-ep010/.github/workflows/` | `tts-lines.yml`, `asr-check.yml`, `asr-mix.yml`, `lt-check.yml`, `render-ep010.yml`, `thumbs-ep010.yml`, `blender.yml`, `rhubarb.yml`, `sfx-gen.yml`, `fetch-font.yml` | pe fiecare repo se pun secretele necesare (`HF_TOKEN` doar dacă se folosește HF); secretele de organizație nu merg pe repo-uri private pe planul gratuit |
| `siphon-ep010/thumbnails/` | `make_ep010_v3.py` ca model | |
| `siphon-ep010/fonts/` | `Fredoka.ttf` + licența OFL | |
| `siphon-core/brand/` | `make_banner.py` ca model | brand nou, fără marca Siphon |
| `siphon-core/research/` | `second-channel-research-2026-12.md`, `fast-growing-channels-2026-11.md`, `title-psychology.md`, `retention-psychology.md`, `suspense-storytelling.md`, `documentary-channels-2026-12.md` | |
| `siphon-core/voices/explainer/` | README + cele 3 candidate respinse | doar ca istoric |
| `siphon-core/PIPELINE-episod-nou.md` | de rescris pentru Whyforia (fără Thomas, fără calendarul HF) | |

## 13. Licențe (doar uz comercial permis; verifică înainte de orice model nou)

Permise: Z-Image-Turbo, FLUX.1-schnell, Qwen-Image v1, Qwen-Image-Edit-2511 (Apache-2.0); ZONOS3-Mini, Qwen3-TTS, Step-Audio-EditX (Apache-2.0); Ming-3.0-tts, Chatterbox (MIT); LongCat-Video-Avatar 1.6, LivePortrait (MIT); Wan 2.2 (Apache-2.0); LatentSync (cod Apache, greutăți OpenRAIL++); Depth Anything V2 **Small** (Apache-2.0); Real-ESRGAN (BSD-3); Pymunk, Rhubarb Lip Sync (MIT); Blender (GPL, rezultatele sunt ale noastre); Fredoka și celelalte fonturi (OFL); Stable Audio Open (gratuit comercial sub $1M venit); LTX-2.x (sub $10M); ACE-Step 1.5 (MIT).
Excluse: FLUX.1-dev, Qwen-Image-2.1, MiniMax-H3-Image, NanoAvatar, Fish Audio, Higgs Audio V3, Voxtral TTS, F5-TTS, Phonon 40M, InsightFace (modelele), Depth Anything Base/Large.

## 14. Reguli de lucru cu proprietarul (valabile și la Whyforia)

1. Răspunsuri **doar în română**; conținutul canalului în engleză.
2. **Automatizarea merge cap-coadă fără să aștepte aprobări** (repo, script, verificări, corecturi). Se întreabă doar deciziile care sunt ale lui: numele, vocea, direcția, titlul și thumbnail-ul final, 4K, orice cost.
3. **Fără teste care consumă cotă sau bani** (Hugging Face ZeroGPU, Kaggle GPU, servicii plătite): se generează doar ce intră în episod și doar cu acordul lui; nimic din creditele HF fără „da” dat înainte. Probele se fac pe CPU.
4. **Task-urile lungi rulează în fundal**: pornești workflow-ul, răspunzi imediat, verifici la mesajul următor sau cu o verificare programată; niciodată buclă de așteptare în chat.
5. **Research de piață: măsoară, nu presupune.** Înainte de „nișă liberă” verifică cine e acolo și cu ce cifre; recomandări puține și verificate. Nu-i da liste „de confirmat”: confirmă singur.
6. **Fără date personale ale proprietarului în repo-uri** (nume, emailuri, conturi personale, căi de pe calculatorul lui) și **fără secrete** în fișiere sau loguri (doar GitHub Secrets). Claude nu introduce parole sau coduri; proprietarul se loghează singur.
7. Nu clona și nu imita voci sau fețe de persoane reale; fără logo-uri reale; fără clipuri din materialul altora.
8. Conformitate YouTube: conținutul AI e declarat, zero sfaturi de investiții, fiecare afirmație cu sursă.
9. Fiecare episod are repo-ul lui; uneltele comune stau în `-core`.
10. Ține acest fișier la zi și fă commit după fiecare decizie.

## 15. Unelte ale sesiunii Claude (ce a mers)

- **GitHub**: `add_repo` (cu push) + `git clone --depth 1` + `register_repo_root`; `gh api` merge doar pe repo-urile atașate (nu pe `orgs/…`); workflow-urile se pornesc cu `gh workflow run` / `gh api …/dispatches` și se urmăresc cu `gh api repos/<org>/<repo>/actions/runs`.
- **Chrome cu extensia Claude** (YouTube Studio, GitHub, Hugging Face): `browser_batch` nu trece de pe un site pe altul într-un singur apel; `file_upload` se apelează singur și acceptă doar fișiere din directorul sesiunii, sub 3,8 MB; paginile de setări ale aplicației Claude nu pot fi atinse.
- **Calculatorul proprietarului** (Mac M5, 16 GB) prin aplicația desktop: `device_bash` ține maximum ~170 s pe comandă, fără apeluri paralele; nu e nevoie de el pentru producție.
- **Verificări programate**: `send_later` (în aceeași sesiune). Atenție: sesiunea veche are programată pentru 7 dec 2026, 14:15, ziua 2 de clipuri Thomas la ep. 008 (`longcat-batch` în `siphon-ep008`); acea sarcină ține de Siphon Files, nu de Whyforia.
- Shell-ul sesiunii nu are acces la Hugging Face (lucrul cu HF se face din Actions cu `HF_TOKEN` sau din Chrome).

## 16. Jurnal de decizii Whyforia

| Data | Decizie |
|---|---|
| 2026-12-06 | Nume: Whyforia. Voce: narator american calm, matur (40+), aleasă de proprietar în Voice Studio (în curs) |
| 2026-12-07 | Pornim canalul. Organizația GitHub `whyforia` cu `whyforia-core` și `whyforia-ep001`; aplicația Claude instalată |
| 2026-12-07 | Document de predare scris (acest fișier) |
