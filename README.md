# whyforia-core

Uneltele comune ale canalului Whyforia (explicații animate 2D): motorul grafic, marioneta, vocea, sunetul, brandul, research-ul.
Fiecare episod are repo-ul lui: `whyforia/whyforia-ep001`, apoi `whyforia-ep002` etc.

Separat complet de Siphon Files.

## Ce e unde

| Folder | Conținut |
|---|---|
| `CLAUDE.md` | contextul complet: decizii, reguli, ce urmează (se citește primul) |
| `PIPELINE-episod-nou.md` | procesul unui episod, pas cu pas |
| `graphics/motion/` | `engine.py` (pycairo + ffmpeg), `toon.py` (kitul de desen animat: marionete, recuzită, fundaluri); `_model_ep010/` = un episod complet, ca model |
| `graphics/puppet/` | prima marionetă (personaj din JSON + fizică Pymunk); `toon.py` e versiunea 2 |
| `scripts/` | voce (ZONOS3-Mini pe CPU), ASR, LanguageTool, subtitrări, efecte sonore |
| `sound/` | mixajul și piesele sintetizate în cod; `_model_ep010/` = planul de sunet al modelului |
| `thumbnails/_model_ep010/` | model de thumbnail desenat din cod |
| `brand/` | identitatea vizuală (de făcut); `_model_siphon/` = model de banner cu zonă sigură |
| `fonts/` | Fredoka (OFL) |
| `voices/` | vocea naratorului (de ales); `explainer/` = candidatele respinse, ca istoric |
| `research/` | research-ul de piață, titluri, retenție, suspans |
| `.github/workflows/` | totul pe CPU, doar `workflow_dispatch`; `model-stills.yml` verifică motorul pe model |

Repo public: fără secrete și fără date personale în fișiere sau loguri.
