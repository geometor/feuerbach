# GEOMETOR Feuerbach — Video Studio Context (`STUDIO.md`)

Project-specific conventions, `.scr` script syntax, SVG visual pipeline, and acoustic vocabulary for producing dual-format (`16:9` 2560x1440 QHD + `9:16` 1080x1920 Shorts) theorem and construction videos in **`geometor/feuerbach`**, powered by `photon-platform/studio` (`~/.local/bin/studio`).

---

## 1. Directory & Package Layout

Each theorem video package lives in `videos/<topic>/` (e.g., `videos/feuerbach_tangency/`):

### Tier 1 — Git-Tracked Source & Manifests
* `script.scr` — Single source of truth with top-level metadata (`prop:`, `title:`, `g_id:`, `folio:`, `enunciation:`, `svg:`), modular `=== <section> ===` boundaries, `[screen: ...]` visual state blocks, `say:` / `say_wide:` / `say_short:` narration lines, and `[sfx:...]` cues. Compiled directly in memory via `photon_platform.studio.script_compiler.load_scenes_or_compile_scr`.
* `youtube.json` — Canonical YouTube broadcast state (`long_id`, `short_id`, `playlist_id`, `published_at`).
* `<prefix>.srt` / `<prefix>.vtt` — Closed caption tracks.

### Tier 2 — Local Git-Ignored Master Media (Archived via `studio archive sync`)
All rendered master media stays directly inside `videos/<topic>/` as real local files (no symlinks to `/home/phi/MEDIA`):
* `<prefix>_1080p.mp4` — `16:9` widescreen master rendered at native **`2560x1440` QHD** (`30.00 fps` CFR, H.264 `yuv420p` + AAC).
* `<prefix>_short.mp4` — `9:16` vertical Short master rendered at native **`1080x1920`** (`30.00 fps` CFR, H.264 `yuv420p` + AAC).
* `<prefix>.wav` / `<prefix>.json` — Full narration audio (`24000 Hz` PCM WAV) and subsegment timing manifest.
* `.tts_cache/` — SHA-256 keyed TTS audio stems.

---

## 2. SVG Assets & Symbolic Screen Notation

`feuerbach` uses **Studio Mode 1 (`slides` — Vector Slide Sequencing)** against the calibrated 5-layer `.euclid-graphic` SVGs exported by `geometor.feuerbach.render.export_all_codex_svgs` into `docsrc/_static/constructions/`:

* `euler_1765_centers.svg` — Euler's four centers `X4, X2, X1, X3` and the Euler line `[ X3 X4 ]`.
* `nine_point_circle.svg` — Nine-point circle `( X5 H1 )`, medial triangle `< M1 M2 M3 >`, and orthic triangle `< H1 H2 H3 >`.
* `feuerbach_tangency.svg` — Fourfold tangency of `( X5 H1 )` with incircle `( X1 X11 )` and excircles `( J1 F1 )`, `( J2 F2 )`, `( J3 F3 )`.
* `feuerbach_incircle_zoom.svg` — Close-up of the internal tangency at `X11 = (6, 8)`.

Every element carries deterministic `id=` attributes (`el-poly-`, `el-line-`, `el-seg-`, `el-circ-`, `el-pt-`, `hl-`, `lbl-`) and canonical `data-ref` / `data-aliases` tokens compatible with `EuclidSvgIndex`:

| Element | Symbolic Token | Examples in `feuerbach_tangency.svg` |
| :--- | :--- | :--- |
| **Point** | `ID` | `A`, `B`, `C`, `X1`, `X5`, `X11`, `J1`, `J2`, `J3`, `F1`, `F2`, `F3` |
| **Line** | `[ P Q ]` | `[ A B ]`, `[ B C ]`, `[ C A ]` |
| **Segment** | `/ P Q /` | `/ A B /`, `/ B C /`, `/ C A /`, `/ X5 J1 /`, `/ X5 J2 /`, `/ X5 J3 /` |
| **Circle** | `( Center RimPt )` | `( X5 H1 )`, `( X1 X11 )`, `( J1 F1 )`, `( J2 F2 )`, `( J3 F3 )` |
| **Polygon** | `< V1 V2 V3 >` | `< A B C >`, `< F1 F2 F3 >` |

---

## 3. Section Architecture & Acoustic Vocabulary

1. **`=== intro ===`** (`[bell:proposition]`) — Title slate, historical source (Erlangen, 1822, §§ 54–57), and canonical Heronian `(15, 13, 14)` triangle.
2. **`=== enunciation ===`** — Statement of Feuerbach's Fourfold Tangency Theorem (`GIVEN` -> `GOAL`).
3. **`=== construction ===`** (`[bell:construction]`) — Step-by-step construction of sides, sidelines, nine-point circle `( X5 H1 )`, incircle `( X1 X11 )`, and three excircles `( J1 F1 )`, `( J2 F2 )`, `( J3 F3 )`.
4. **`=== demonstration ===`** (`[bell:insight]`) — Quadrance center-distance identities (`Q(X5, X1) = (R/2 - r)^2`, `Q(X5, Jk) = (R/2 + r_k)^2`), collinearity of centers with tangency points (`X11`, `F1`, `F2`, `F3`), and the Feuerbach triangle `< F1 F2 F3 >`.
5. **`=== review ===`** (`[review: auto | pace: 0.90]`) — Fast visual recap across constructed steps.
6. **`=== outro ===`** — Codex citation (`geometor/feuerbach`) and closing chord `[sfx:qed]`.
