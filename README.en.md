# NAI5 Prompt Craft (`nai-prompt-craft`)

<p align="center">
  <a href="README.md">简体中文</a> | <strong>English</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Version-v3.4.2-blue" alt="Version v3.4.2">
  <img src="https://img.shields.io/badge/Target-NovelAI%20Diffusion%20V5%20%2F%20V4.5-purple" alt="NovelAI V5 / V4.5">
  <img src="https://img.shields.io/badge/Standard-Agent%20Skills-green" alt="Agent Skills">
  <img src="https://img.shields.io/badge/Launcher-Aaalice%20NAI%20Launcher-orange" alt="Aaalice NAI Launcher">
  <img src="https://img.shields.io/badge/Python-Stdlib%20Only-lightgrey" alt="Python Stdlib Only">
</p>

A structured Agent Skill for **NovelAI Diffusion V5** (with **V4.5** compatibility) covering **director-style composition ideation, two-layer prompt compilation, precise character positioning & scale control, multi-character & comic panel continuity, reference-image reverse prompting, and surgical prompt debugging**.

Built with progressive disclosure (a lean `SKILL.md` router + 9 orthogonal reference modules) and bundled with a **39,498-entry offline reference snapshot** plus a **zero-dependency Python toolchain** that integrates directly with **Aaalice NAI Launcher's** local tag databases.

---

## Key Features

- **Three-Entry Routing + Early Fork Clarification + Two-Stage Director Gate**
  - **Visual-First Theme Pitching & Single-Frame Self-Sufficiency**: When you ask for theme ideas, proposes 1–2 vivid single-frame visual sentences first before expanding composition tables; switching batches shifts the underlying visual mechanism or mood channel, and single-image gags/stories must pass the **single-frame test** (self-explanatory without before/after backstory). Once a theme is chosen without settled framing, Stage 1 proposes 2–3 differentiated composition options and **hard-stops for your pick** before Stage 2 compilation.
  - **Early Fork Gate (Respecting Settled & Delegated Choices)**: Inherits settled or user-delegated choices directly, while bundling any remaining user-owned forks that alter subject, pose, composition, or reference art style into one concise upfront question before running heavy lookups.
  - **Fast-Track & Exact Local Edits**: Skips Stage 1 when framing is already settled; locks unedited text character-for-character during targeted revisions (reporting out-of-scope lint notes without altering locked segments).
- **Intent-Driven Two-Layer Compilation + 5-Inertia Checklist + Anti-Prior Decoupling**
  - Art-theory vocabulary stays strictly inside the planning phase. When compiling English prompts, the skill anchors **verified canonical Danbooru skeleton tags** first and adds concise natural language for layout, contact, and geometry—**strictly on-demand, intentionally omitting conflicting defaults** (such as 3D lighting paths for flat negative-space blending, or unified lighting for deliberately split 2D-on-photo media).
  - Instead of fragile "conventional vs. abstract" taxonomies or rigid genre/material lists, every prompt is checked against **5 fixed NovelAI dataset inertias** (camera-hogging & forced face-turn, bidirectional 3D shading & automatic dark-scene fill light, commercial-polish harmonization, blank/grain fill-in, and 3D-objectifying flat graphics or regressing non-standard/abstract media `X` back into default flesh/surfaces of borrowed form `Y`)—triggering surgical subtraction, targeted negative weights, `Quality Tags` / `UC Preset` / **V5 `Effort (High / Medium)`** switches, a **single-block high-weight gate (`1.8–4.0`)** strictly for low-post core mechanism tags, and a **NAI-adapted 3-step Anti-Prior Decoupling Protocol** (forbidding unindexed prose negations like `no halo` / `rather than ...` while keeping trained canonical `no_*` tags like `no shoes` and `no headwear`).
  - Uses live tag post-count & co-occurrence checks (`tag` / `related` / `suggest`) plus an empirically verified Danbooru semantic-trap table separating **all-context false-meaning traps** (`2d`, `fuchsia`, `crop`, `nostalgic`, `headshot`, `deformed`) from **context-mismatch traps** (`multiple views` turnaround sheets vs. in-scene `reflection`, underwater-skewed `refraction`, viewer-facing `reaching out` vs. `reaching`, `collage`, `triangle`).
- **Empirically Verified Subject Position, Scale & Empty-Scene Anchoring**
  - Uses **camera optical legibility & visual-protagonist hierarchy** (rather than rigid bounding-box height percentages—naturally sparing horizontal lying/crouching close-ups and normal group medium shots) to solve Detail Gravity across both wide landscapes and small figures inside colossal structures/gems:
    1. When environment or a colossal container dominates and facial micro-details fall below optical legibility, **drop `full body`** (`1.3–1.4::very wide shot, distant, scenery::` for landscapes; `wide shot` + container-led framing for giant interiors; distant-box-only removal for near+far depth shots);
    2. **Keep the small-scale character box intact for V5 free-canvas `Custom` placement** (and unlock `other, ...` boxes when `no humans` subjects/props need exact canvas coordinates), strip local `>1.0` portrait boosts, and **wrap appearance/outfit in `0.65–0.75::...::`**;
    3. Project facial traits by optical legibility (stripping unreadable micro-marks and occluded footwear); adds **same-depth horizontal alignment anchors** and **empty-scene anti-prop-inflation rules**;
    4. Escalates cleanly to **color-block sketch + Img2Img** or **wide-shot base + localized Inpaint OC redraw** when pixel-exact framing is required.
- **9-Dimension Two-Tier Composition + Film & East Asian Art Translation**
  - **4 Mandatory Chassis Items** (aspect ratio & spatial system, shot size & cropping tension, camera/observer POV & gaze, value/Notan key) + **1–2 Optional Visual Hooks** to prevent bloated "form-filling" prompts.
  - Translates breathing-space rules (eye room, motion space, headroom), cinema blocking (clean/dirty single, depth & triangular blocking), and traditional Chinese composition (*Gaoyuan / Shenyuan / Pingyuan*, corner framing, *Yihe Liang'an*, *Zhezhi*, negative space & veil/reveal) into concrete NAI-renderable English descriptions.
- **Three Color Modes & Narrative Anti-Bias Controls**
  - Branches cleanly by genre: **Restricted Palette** (subtraction-based color control while avoiding the `monochrome` grayscale trap on color art), **Polychromatic Pop** (global vibrant tags stabilized by `thick outlines` and `high contrast`), and **Abstract / Constructivist** material focus.
  - Counters NAI dataset priors (`-1::looking at viewer::`, `no humans`, `-1::simple background::`) and supports native Prompt Randomizer `||A|B|C||` for normal-step batch composition testing.
- **Comic Panels, Source-Verified Text Rendering & Flexible Spot-Color Grayscale**
  - Three-part comic Base Prompt (page spec → panel-by-panel shots → character continuity), position-based panel names, merged anonymous-hands containers, unframed foreground overlays, and V5 free-canvas panel placement notes.
  - **Source-verified dual text modes** aligned with official docs and Launcher's `NovelAiAutoText` (single inline `"text"` per carrier in V5 auto mode, or trailing blank-line `Text: ...` in manual mode—eliminating duplicate text extraction caused by colonless `Text"..."`, while separating V4.5 English-only & `None` UC rules).
  - Exact luminance-based monochrome and flexible selective spot-color (`spot color` for arbitrary objects as well as colored eyes/hair) conversion.
- **Strict Guardrails & User Ownership**
  - **User-managed positive quality/score/meta/year tags**: Never auto-injects `masterpiece`, `best quality`, `year YYYY`, etc.; always reminds you to disable official Quality Tags (`no text`) whenever rendered text is required.
  - **Unified numeric weights** (`1.2::xxx::` / `-1::xxx::`, including trailing-digit `, ::` protection to prevent noise explosions) and conflict-aware optional UC candidates.
  - **Reference reverse-prompting**: Never puts original artist names into positive prompts, asks before including original art style, and strictly isolates per-image edits from unrelated future images.
- **Dual Local Toolchain (Python Stdlib Only)**
  - **Offline Reference Search** (`scripts/site_reference.py`): Queries 39,498 bundled codex entries across 13 collections, tutorials, and community notes directly from verified 4 MiB split archives in memory.
  - **Local Tag Validation** (`scripts/tag_lookup.py` / `search_tags`): Read-only lookup against Aaalice NAI Launcher's Danbooru/e621, Chinese dictionary, and co-occurrence databases with `--stdin --compact` temp-file-free single-pass validation, bare-word artist-collision trapping (`artist_trap`), targeted `--with-related` co-occurrence checks, batch `tag` lookup, `stripped_labels` header separation, and syntax linting (`unclosed_weight`, `digit_before_close`, `legacy_weight`, `unclosed_randomizer`, `text_no_colon`).

---

## Repository Layout

```text
.
├── README.md                          # Chinese README (kept outside skill folder for packager allowlist)
├── README.en.md                       # English README
└── nai-prompt-craft/                  # Ready-to-install / ready-to-package Skill directory
    ├── SKILL.md                       # Main entry: 3-entry router, 2-layer compiler, guardrails & index
    ├── agents/
    │   └── openai.yaml                # Agent interface metadata
    ├── references/                    # 9 orthogonal on-demand reference modules
    │   ├── syntax-and-fields.md       # Weight gate, 5-inertia checklist, single/multi-char fields, UC, Randomizer, text, exact edits
    │   ├── position-and-size.md       # Position & size control (anti-detail-gravity formula, V5 canvas, Img2Img/Inpaint)
    │   ├── composition-and-craft.md   # 9-dim 2-tier staging, film/Chinese art translation, IP/OC, outfits, mirrors
    │   ├── style-and-reverse.md       # 3 color modes, reverse-prompting & structural-mechanism gray zone, poison/co-occurrence trap table, monochrome table
    │   ├── comic-panels.md            # 3-part comic prompts, strict cross-page continuity, bubbles & spot color
    │   ├── params-and-versions.md     # V5 Full / Curated / V4.5 capacities, V5 tags, params & legacy migration
    │   ├── troubleshooting.md         # Surgical debug discipline, 20+ symptom fixes & pre-delivery checklist
    │   ├── examples.md                # 8 real-world examples (all lint-verified against live Launcher DB)
    │   └── tools-and-sources.md       # 13 offline codex books, tag DB validation & packaging rules
    ├── scripts/
    │   ├── site_reference.py          # Offline codex search & audit engine (stdlib only)
    │   ├── tag_lookup.py              # Launcher local tag DB lookup, zh->en translate, co-occurrence & linter
    │   └── package_skill.py           # Aaalice NAI Launcher archive builder & pre-export security check
    └── assets/
        ├── site-reference.parts.json  # Split-snapshot manifest & SHA-256 checksums
        └── site-reference.zip.part*   # 4 MiB split archive parts (reassembled & verified in memory)
```

---

## Installation & Packaging

### Option 1: Import into Aaalice NAI Launcher (Recommended)

1. Download the latest `nai-prompt-craft-v3.4.2-aaalice.zip` from **Releases** (or package it locally using Option 3 below).
2. Open [Aaalice NAI Launcher](https://github.com/Aaalice233/Aaalice_NAI_Launcher) and import the ZIP archive in Skill Management (replace older versions rather than running two prompt-craft skills simultaneously).
3. Inside Launcher's built-in assistant, tag checks run automatically via `search_tags`.

### Option 2: Claude Code / Codex / Cursor / Antigravity & Other Agent Clients

Copy the entire `nai-prompt-craft/` folder into your client's skills directory (preserving `nai-prompt-craft/SKILL.md` along with `references/`, `scripts/`, and `assets/`).

- If Aaalice NAI Launcher is installed on the same machine, `scripts/tag_lookup.py` auto-discovers its read-only tag database; you can also point to it via `NAI_LAUNCHER_DATA` or `--data-dir`.
- Without Launcher installed, all prompting, ideation, and offline codex search features still work normally (the assistant will clearly note when tag-DB validation is skipped).

### Option 3: Repackage After Customization

From inside `nai-prompt-craft/` (Python 3.10+, no external packages required):

```bash
python -X utf8 scripts/package_skill.py
```

This validates the `SKILL.md` versioned frontmatter, strict file allowlist, LF-only line endings, PrivateDataGuard-compatible absolute-path & credential checks, snapshot SHA-256 integrity, and ZIP CRC, producing `nai-prompt-craft-vX.Y.Z-aaalice.zip` next to the skill directory.

> **Note**: Keep `README.md` and `README.en.md` outside `nai-prompt-craft/` (at the repository root) so `package_skill.py`'s allowlist check remains clean.

---

## Example Prompts to Trigger the Skill

- **Full Creation Mode (Two-Stage Director Gate)**
  > "Design an illustration of a girl watching the sunset on a school rooftop after class. Give me 3 composition options with distinct moods and camera angles first."
- **Fast-Track Compilation**
  > "Direct prompt: wide shot of a meadow with billowing white bedsheets on a diagonal clothesline, small girl (~1/3 frame height) at lower center-right hugging a pillow with eyes closed, keep my OC outfit without zooming in."
- **Reference-Image Reverse Prompting**
  > "Reverse-prompt this image for NovelAI V5 without original artist tags." *(The assistant will ask whether to include the original art style before delivering the final prompt.)*
- **Surgical Debug**
  > "The layout and lighting from the last generation are great, except she keeps staring at the camera and her hair looks too grey. Fix only those two issues without touching the rest."

---

## CLI Utilities Quick Reference

Run inside `nai-prompt-craft/`:

```bash
# Offline codex lookup (poses, outfits, compositions, or artist references when explicitly requested)
python -X utf8 scripts/site_reference.py summary
python -X utf8 scripts/site_reference.py search "滑冰" --book raven_composition
python -X utf8 scripts/site_reference.py search --book raven_composition --id raven_composition-3062 --full
python -X utf8 scripts/site_reference.py audit

# Local Launcher compact tag DB validation & lookup
python -X utf8 scripts/tag_lookup.py meta
python -X utf8 scripts/tag_lookup.py lint --stdin --compact --with-related "blending" < draft.txt
python -X utf8 scripts/tag_lookup.py zh "过膝袜"
python -X utf8 scripts/tag_lookup.py tag "thighhighs, blending"
python -X utf8 scripts/tag_lookup.py related "school uniform, pleated skirt"
```

---

## Changelog Highlights

- **`v3.4.2`**: Telemetry-driven workflow & toolchain efficiency upgrade paired with creative ideation refinements—(1) **`tag_lookup.py` Artist-Trap Fix & Single-Pass Stdin/Compact Pipeline**: catches bare tags without `artist:` that directly or via alias hit artist entries (e.g., `fuchsia`, `2d → nidy`) as `artist_trap` instead of returning `ok` or advising replacement with an artist name; separates recognized section headers (`Base Prompt:`, `Character N:`) into `stripped_labels` so valid headers never pollute `warnings`; adds `--stdin`, `--compact`, targeted `--with-related`, and multi-tag batch `tag` queries to eliminate multi-step temp-file loops and redundant lookups; (2) **Upfront Fork Gate & Conflict-Driven Lookup Scope**: honors settled and user-delegated choices while asking remaining composition/pose/style forks upfront before running full compilation; defaults to self-sufficient `SKILL.md` execution and checks only conflict-relevant reference sections and inertias without rigid count caps, redundant multi-DB queries, slow auto-tagger detours, or unnecessary image-cropping scripts, while keeping automatic lint fixes strictly inside authorized edit scopes; (3) **Visual-First Theme Pitching & Single-Frame Self-Sufficiency**: pitches 1–2 vivid single-frame visuals first on theme requests, shifts visual mechanisms or mood channels when asked for a fresh batch, and enforces single-frame self-sufficiency for standalone gags and narrative moments.
- **`v3.4.1`**: Replaced rigid cutoffs and material lists with three unified first-principles axioms—(1) **De-enumerated Medium-`X` vs. Form-`Y` Subject Inversion**: generalized Inertia ⑤ beyond cloud/water/fire/smoke to any unconventional or abstract medium (light, ink, particle swarms, brushstrokes, fragments), making actual medium `X` the grammatical subject, following `X`'s own optical/edge physics, and dynamically stripping conflicting default surfaces of borrowed form `Y`; (2) **Camera Optical Legibility over Rigid `<45%` Height Cutoffs**: unified wide landscapes and small figures inside colossal containers (such as giant faceted gems) plus portrait-OC projection while naturally sparing horizontal lying/crouching close-ups and normal multi-character medium shots; (3) **Corpus Ground-Truth Alignment**: distinguished trained canonical `no_*` tags (`no shoes`, `no headwear`) from free-prose negations, separated all-context poison tags from context-mismatch tags (`multiple views` turnaround sheets vs. in-scene `reflection`, underwater-skewed `refraction`, `reaching out` vs. `reaching`), and broadened abstract-theme objectification (e.g., `time` → facet/spatial geometry instead of cliché clocks).
- **`v3.4.0`**: Full independent red-team cross-audit verified against Aaalice NAI Launcher's Dart source and NovelAI official docs—(1) **Fixed Double Text Extraction**: verified in `novelai_auto_text.dart` that colonless `Text"..."` alongside inline quotes extracts text twice; upgraded to **V5 single-inline-quote auto mode** + **trailing blank-line `Text: ...` manual mode**, with pre-tokenization literal stripping and `text_no_colon` warnings in `tag_lookup.py`; (2) **Live-Tested 5-Inertia Upgrades**: added **material-as-grammatical-subject + zero solid anatomy + round-1 `-2::feathers, wings, beak, cel shading, flat color, lineart::`** for pure cloud/water/fire creatures (exempting intentional hybrids), **bidirectional dark-scene fill-light suppression** (`-1.2::overexposure::`), and **shot-matched visible geometry evidence** for pure back views and extreme angles; (3) **Official V5 `Effort` & V4.5 Calibration**: integrated V5 **`Effort (High vs. Medium)`** awareness (Medium locks 14 steps / Euler A and disables custom UC), V4.5 English-only text & `None` UC differences, Launcher `|` 6-character paste cap, and per-character `Character N Undesired Content`; (4) **Unlocked `other` Custom Positioning for `no humans` Subjects**, generalized distant-box down-weighting for foreground+background depth shots, expanded half-monochrome rules to arbitrary `spot color` targets, and re-linted all 8 examples.
- **`v3.3.0`**: Red-teamed and adapted 6 high-signal prompt-craft disciplines specifically for NovelAI V5 (filtering out MOSS-specific pitfalls like finger-counting, metric cm units, and off-frame color-reference noun leaks): added a **NAI-branching 3-step Anti-Prior Decoupling Protocol**, **prompt trimming priority order** (cutting meta-commentary first), **narrative-breach ideation & guarded emotion-to-geometry translation**, **aspect-ratio contact-chain recalculation & NAI hand safety rules**, **same-depth horizontal scale anchors & empty-scene anti-prop-inflation**, **5 anti-hallucination reverse-prompting rules** (face-visibility check, uncertainty down-granularity, saturation/black-level bias guard, steal-one-decision rule, blind back-reading), **unified structural ink & partial-occlusion text protection**, and **5-column feedback convergence (Keep / Amplify / Quiet / Remove / Add)**; added `nostalgic` to the Danbooru poison-tag table.
- **`v3.2.0`**: Replaced rigid genre-template assumptions with **Intent-Driven Two-Layer Compilation + a 5-Inertia Prior Checklist** (centering/detail-gravity, 3D lineart/shading, commercial-polish harmonization, negative-space/grain fill-in, and 3D-objectification of flat graphics), seamlessly handling figure-ground blending, split mixed-media collages, optical illusions, abstract/surreal art, and any hybrid gray zone without locking the LLM into fixed recipes; added a **single-block high-weight gate (`1.8–4.0`)** for low-post core mechanism tags, Quality Tags/UC switching for raw/non-glossy styles, structural-mechanism handling & watermark stripping in reverse prompting, and an empirically audited Danbooru poison-tag & co-occurrence trap table (`2d`, `fuchsia`, `real life insert`, `collage`, `triangle`, `heart`, `crop`).
- **`v3.1.2`**: Codified the empirically verified **Anti-Detail-Gravity 4-step formula** for wide/distant small-character shots (drop `full body`, boost `1.3–1.4::very wide shot, distant, scenery::`, keep `Character 1` for V5 `Custom` placement while down-weighting OC tags to `0.65–0.75::...::`, and strip micro-face & occluded footwear tags); added wide-base + Inpaint OC-swap workflow, `wind` vs `blowing` disambiguation, and verified Example 4.
- **`v3.1.1`**: Enforced **two-layer strong-skeleton compilation** and Stage-1 commitment checks in Stage 2; audited all 257 inline tags against live Launcher DB and removed `headshot` (gunshot), `deformed` (chibi), `medium shot`, `vn bg`, and medium aliases; added `unclosed_randomizer` detection to `tag_lookup.py`.
- **`v3.1.0`**: Introduced three-entry routing & hard-stop two-stage director gate, 9-dimension two-tier composition staging, film blocking & Chinese traditional composition entity translation tables, three genre-routed color modes (with `monochrome` color-art warning), narrative anti-bias controls, and Prompt Randomizer `||A|B||` support.
- **`v3.0.0`**: Major architectural slim-down (18 bloated docs / 225 KB → 10 clean orthogonal modules); added dedicated [position-and-size.md](nai-prompt-craft/references/position-and-size.md) guide, IP vs OC redlines, monochrome/half-monochrome luminance table, conflict-aware UC stripping, and V5 `alpha transparency` support.

---

## References & Acknowledgements

- [NovelAI Official Documentation](https://docs.novelai.net/)
- [Aaalice NAI Launcher](https://github.com/Aaalice233/Aaalice_NAI_Launcher)
- [QuickTagCloud Public Codex Snapshot](https://novelai.quicktagcloud.com/)
- Methodological inspiration & cross-calibration: [Miint-Sunny/nai5-prompting](https://github.com/Miint-Sunny/nai5-prompting), [1756141021/tag-skill](https://github.com/1756141021/tag-skill), [nevertoday/350-layout-compositions](https://github.com/nevertoday/350-layout-compositions), and [Luxvanyu/prompt-craft](https://github.com/Luxvanyu/prompt-craft)
