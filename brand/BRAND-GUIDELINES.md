# Magitech Brand Guidelines (v2.0.0: 01 · Spark)

Canonical identity standard for **Magitech** (`magitech-ai`) and its product ecosystem. All visual specifications below trace directly to the locked **01 · Spark** (`16x16` Pixel-Grid Fire Familiar) brand system, `tokens/tokens.json`, `tokens/tokens.css`, `tokens/contrast-audit.json`, and `final/logos/manifest.json`.

---

## 1. Brand Essence & "Logo = Mascot" Thesis

Magitech is an AI software company building for a world where people work alongside AI agents and autonomous systems. Magitech does not train frontier foundation models; it builds the kernels, composable runtimes, coding agents, device automation layers, and offline voice interfaces that turn models into dependable software.

### Clarke's Third Law Positioning
> "AI should feel a little like magic. The engineering behind it should earn your trust."
> (Arthur C. Clarke, *Profiles of the Future*, 1962)

Our identity holds both halves in tension:
- **Surface Wonder**: Tools respond with quiet speed, warmth, and calm clarity.
- **Verifiable Rigor**: Trust comes from explicit contracts, not slogans. Core repositories (`animas`, `magitech-harness`, `mth-plugins`, and shared org CI) enforce **100% statement and branch coverage** (`--cov-fail-under=100 --cov-branch`), append-only event logging (`Model-visible <=> Logged`), deterministic projection (`derive_messages()`), reversible LIFO effects (`ctx.effect`), and cryptographic argument-digest approvals (`sha256:...`).

### Logo = Mascot (`Spark`)
Following the Clawd lineage in developer tooling, **Spark** is simultaneously Magitech's primary brand mark, `16px` favicon, and `home-swe-home` (`hsh`) / `mth` CLI terminal companion. Spark is a living `16x16` integer pixel-grid Fire Familiar (`8u = 1px`, `viewBox="0 0 128 128"`): kinetic and expressive in a terminal banner, yet mathematically exact on an integer grid with zero hand motifs, zero smooth teardrop clichés, and zero rounded container tiles.

### Core Axiom
**Everything is a Component.** Complex capabilities assemble from explicit, reversible modules mounted onto a `Context` via `apply(ctx)`.

---

## 2. Voice, Tone & Real Copy Examples

### Voice Attributes
1. **Precise**: Name exact seams, contracts, and invariants (`Context`, `waterfall`, `disposer`, `manifest.json`).
2. **Calm**: Speak with understated technical conviction. Never shout or oversell.
3. **Candid**: State constraints, upstream lineage (`NOTICE`), non-goals, and license boundaries openly.
4. **Concrete**: Lead with runnable commands, schemas, and verifiable behavior.

### Tone Calibration
| Surface | Register | Standard |
| :--- | :--- | :--- |
| **Organization Overview** | Measured, direct | State what Magitech builds and why it earns trust. |
| **Technical Docs & READMEs** | Architectural, reproducible | Put exact commands, seams, and caveats upfront. |
| **CLIs (`mth`, `hsh`, `voice-io`)** | Terse, deterministic | Clean output on `stdout`, diagnostics on `stderr`, zero filler prose. |
| **Audit & Governance (`hsh-review`)** | Evidence-cited | Separate untrusted claims from verifiable facts. |

### Canonical Tagline System
- **Primary Statement**: `AI should feel a little like magic. The engineering behind it should earn your trust.`
- **Short Social / Banner Line**: `Dependable infrastructure for autonomous systems.`
- **Architectural Axiom**: `Everything is a Component.`
- **CI / Rigor Line** *(use only where the 100% CI floor applies)*: `Composable runtimes. 100% tested.`

### Prohibited Writing Tells & Copy Examples
Per `slop-eval` (`tells.md` W1, W2, W3), ban em-dash spam (`W1`), filler copy walls (`W2`), fake metrics (`W3`), and AI-hype vocabulary (*supercharge, revolutionize, next-gen, seamless, unleash, elevate, unlock the power of, game-changer, delve*).

| Context | Avoid (Slop / Hype) | Use (Magitech Voice) |
| :--- | :--- | :--- |
| **Org Headline** | "Supercharge your AI workflows, with seamless autonomous magic at 10x velocity." *(W3, hype)* | "Dependable infrastructure for autonomous systems." |
| **Runtime Copy** | "Harness the power of next-gen agents, built with love and 99.9% smarter reasoning." *(W3, cliché)* | "Built on `animas`, `magitech-harness` persists turns as an append-only JSONL log and reconstructs history with `derive_messages()`." |
| **Voice I/O Copy** | "Crystal-clear neural voices that bring your assistant to life effortlessly." *(hype)* | "Offline, CPU-only bidirectional `SpeechToText` and `TextToSpeech` SDK with VAD endpointing and barge-in cancellation." |
| **Coverage Proof** | "Battle-tested enterprise reliability trusted by teams worldwide." *(W3)* | "`animas` and `magitech-harness` enforce 100% statement and branch test coverage in CI (`--cov-fail-under=100 --cov-branch`)." |

---

## 3. Spark `16x16` Grid Anatomy & Terminal Companion Guidelines

### Master Sprite Construction (`viewBox="0 0 128 128"`)
Spark is constructed on an exact **`16x16` integer pixel grid** where **`8u = 1px`**. Adjacent cells of each layer are merged into seam-free orthogonal SVG `<path>` shapes with zero `<text>`, `<filter>`, `<image>`, or gradient elements.

| Layer / Feature | Grid Coordinates (`16x16` cells) | Architectural & Optical Spec |
| :--- | :--- | :--- |
| **Asymmetric Flame Crown** | Peak at `row 1, col 8`; stepped tongues at `row 4`; detached floating ember spark at `row 2, col 4` | Breaks symmetry so Spark reads as a living flame rather than a static blob |
| **Clawd-Lineage Silhouette** | Active footprint `cols 2..13` (`x = 16..112`), `rows 1..13` (`y = 8..112`); outstretched flame-arms at `rows 7-8, cols 2 & 13`; stubby feet at `row 13, cols 5-6 & 9-10` | Establishes familiar character, stance, and immediate terminal charm |
| **Outer Ember Shell** | `#E85D35` (Dark) / `#B83718` (Light) | High-contrast outer flame silhouette (`>= 5.32:1` light, `>= 5.62:1` dark) |
| **Inner Solar Core** | `cols 5..10, rows 5..11`; `#F7C844` (Dark) / `#F0A824` (Light) | Luminous inner heat chamber creating a layered two-tone flame |
| **Twin Sentient Eyes** | Two `1x2` vertical cutouts (`cols 6 & 9, rows 8-9`; `M48,64h8v16h-8zM72,64h8v16h-8z`) | Full `1px` (`8u`) core margin on every side and diagonal corner; zero pixel corner pinches |

### Wordmark & Emblem Craft
- **`MAGITECH` Vector Wordmark**: Custom pure-`<path>` 7-row pixel-architectural letterforms (`0` `<text>` elements) whose stroke weight matches a single sprite module, with `M`'s inner V aligned optically to the crossbar midline (`row 3`).
- **Guild Monolith (`magitech-emblem-*.svg`, `512x512`)**: Vertical monolith framing Spark above a hairline rule and architectural `MAGITECH` wordmark rendered strictly as `<path>` geometry.

### Terminal Unicode & ANSI Companion Guidelines
Spark serves directly as the CLI companion in `hsh`, `mth`, and `voice-io` banners (`final/logos/terminal/`):
- **Half-Block Resolution (`16x16` -> `8` terminal rows)**: Render two vertical sprite pixels per character cell using Unicode half-block glyphs (`▀`, `▄`, `█`, and space) so Spark maintains square `1:1` pixel proportions in standard `1:2` monospace terminal cells.
- **24-Bit ANSI Palette**: Map Outer Ember to `38;2;232;93;53` (`#E85D35`), Inner Solar Core to `38;2;247;200;68` (`#F7C844`), and eyes/ground to terminal background or `38;2;13;12;15` (`#0D0C0F`).
- **1-Bit / No-Color Parity (`NO_COLOR=1`)**: Fall back cleanly to monochrome Unicode half-blocks (`▀`, `▄`, `█`) using negative-space cavity rules so Spark remains crisp in piped logs, CI consoles, and `NO_COLOR` environments.

### Canonical Asset Suite (`final/logos/`)
- **Standalone Marks (`128x128`)**: `magitech-mark.svg`, `magitech-mark-light.svg`, `magitech-mark-dark.svg`, `magitech-mark-mono-black.svg`, `magitech-mark-mono-white.svg`, `favicon.svg`
- **Circular-Safe Avatars (`512x512`)**: `avatar-light.svg` (`#F7F4EE` ground), `avatar-dark.svg` (`#0D0C0F` ground)
- **Wordmarks**: `magitech-wordmark-light.svg`, `magitech-wordmark-dark.svg`, `magitech-wordmark-mono-black.svg`, `magitech-wordmark-mono-white.svg`
- **Horizontal Lockups (`640x160`)**: `magitech-lockup-horizontal-light.svg`, `magitech-lockup-horizontal-dark.svg`, `magitech-lockup-horizontal-mono-black.svg`, `magitech-lockup-horizontal-mono-white.svg`
- **Stacked Lockups (`540x320`)**: `magitech-lockup-stacked-light.svg`, `magitech-lockup-stacked-dark.svg`, `magitech-lockup-stacked-mono-black.svg`, `magitech-lockup-stacked-mono-white.svg`
- **Emblems (`512x512`)**: `magitech-emblem-dark.svg`, `magitech-emblem-light.svg`
- **Raster Exports (`final/logos/png/`)**: `favicon-16.png`, `favicon-32.png`, `favicon-64.png`, `favicon.ico`, `apple-touch-icon-180.png`, `icon-512.png`, `icon-512-dark.png`, `emblem-512-dark.png`, `emblem-512-light.png`, plus `1200px`-wide horizontal and stacked lockups in all four colorways.

---

## 4. Clearspace, Avatar Padding & Minimum Sizes

| Asset Form | Clearspace Rule | Minimum Digital Size | Circular Crop Rule |
| :--- | :--- | :--- | :--- |
| **Standalone Mark (`128x128`)** | **`>= 24u` (`3` sprite pixels)** perimeter clearance on open canvases | **`16x16px` native** (`png/favicon-16.png`, `1:1` pixel-exact with `L=2, R=2, T=1, B=2` edge clearance) | Keep edge-to-edge `128x128` for `favicon.svg` on `#0D0C0F` tile |
| **Horizontal Lockup (`640x160`)** | **`>= 32u` (`4` sprite pixels)** perimeter padding and mark-to-wordmark gutter | **`120px` width** (below `120px`, switch to standalone Spark mark) | Do not place lockups inside circular avatars |
| **Stacked Lockup (`540x320`)** | **`>= 32u` (`4` sprite pixels)** perimeter minimum | **`100px` width** (below `100px`, switch to standalone Spark mark) | Do not place lockups inside circular avatars |
| **Org Avatar (`512x512`)** | Generous circular-safe padding around centered Spark | `32x32px` avatar thumbnails (`png/icon-512.png`, `png/icon-512-dark.png`) | Sprite footprint stays within **`max_r <= 216px < 256px`** (`>= 40px` margin inside GitHub circular masks) |

---

## 5. Monochrome Cavity & Explicit Misuse Rules

### Monochrome Cavity Rules (`mark-mono-black.svg`, `mark-mono-white.svg`)
- **True Negative-Space Core Cavity**: In 1-bit monochrome (`#000000` on white or `#FFFFFF` on black), the inner solar core is knocked out as a **true negative-space cavity** separating the outer flame shell from the two positive `1x2` pixel eyes.
- **Zero Tonal Shading**: Never simulate the solar core with halftone dots, opacity steps, or gray fills in 1-bit exports. Both flame layering and facial expression remain legible through pure positive/negative contrast.

### Surface Integrity
- **Bare Silhouette Mandate**: Spark always stands bare directly on the surface (`K12`/`K24` compliance). Never trap Spark inside a rounded squircle, app-store tile, or decorative badge box (except the full-bleed `0px`-radius `#0D0C0F` browser favicon tile).
- **Light Surface**: Use `*-light.svg` on **Warm Alabaster Paper (`#F7F4EE`)** or elevated `#EFECE4`.
- **Dark Surface**: Use `*-dark.svg` on **Carbon Obsidian (`#0D0C0F`)** or elevated `#151319`.

### Explicit Misuse (Prohibited)
1. **No Hand Motif**: Never add a human or robotic hand holding the flame. Spark is the mark and mascot.
2. **No Tinder Teardrop or Smooth Flame Cliché**: Never replace Spark's `16x16` integer pixel-grid silhouette with smooth Bezier teardrops, Firefox swirls, or generic emoji flames (`🔥`).
3. **No Squircle Box or Container Tile (`K12`, `K24`)**: Never place Spark inside a rounded squircle, pill, or gradient badge.
4. **No Blue-Purple or Neon Gradients (`C1`, `C6`, `C13`)**: Never replace flat mineral/ember fills with blue-purple, cyan-indigo, or rainbow gradients.
5. **No AI Tropes (`K27`)**: Never add four-point AI sparkles, wizard hats, wands, runes, crystal balls, or orbital rings.
6. **No Verdigris Inside the Spark Mark**: **Deep Verdigris (`#1E6C5F`)** and **Patinated Verdigris (`#4AA896`)** are strictly semantic UI pass/verified tokens. Never recolor Spark's flame or core with Verdigris.
7. **No Live `<text>` Substitution**: Never re-typeset the `MAGITECH` wordmark using system or Google fonts (`T1`/`T9`) inside canonical lockups.

---

## 6. Color System & Verified WCAG 2.1 Contrast Table

All tokens live in `tokens/tokens.json` and `tokens/tokens.css`. Every foreground/background pair is machine-verified by `tokens/verify_contrast.py` (`tokens/contrast-audit.json`: **170/170 checks passed, 0 failed, 0 CSS parity errors**).

### Core Theme Tokens
| Role | Token (`--mg-*`) | Light Mode | Dark Mode | Intent |
| :--- | :--- | :--- | :--- | :--- |
| **Canvas Ground** | `--mg-surface-canvas` | `#F7F4EE` *(Warm Alabaster Paper)* | `#0D0C0F` *(Carbon Obsidian)* | Primary page / README background |
| **Elevated Surface** | `--mg-surface-elevated` | `#EFECE4` | `#151319` | Cards, panels, sticky headers |
| **Recessed Surface** | `--mg-surface-recessed` | `#E7E3D9` | `#1B1821` | Code blocks, terminal wells |
| **Structural Seam** | `--mg-surface-seam` | `#DDD8CC` | `#2A2633` | Self-colored 1px tonal borders |
| **Interactive Border** | `--mg-border-interactive` | `#807A70` | `#75707D` | Inputs, toggles, active controls (`>= 3.0:1`) |
| **Focus Width / Color** | `--mg-border-focus-width` / `--mg-border-focus` | `2px` / `#B83718` | `2px` / `#E85D35` | Keyboard `:focus-visible` indicator |
| **Primary Ink** | `--mg-ink-primary` | `#131215` *(Obsidian Ink)* | `#F5F2EB` *(Chalk)* | Headings, body copy, wordmark |
| **Secondary Ink** | `--mg-ink-secondary` | `#5B5650` | `#A19BA8` | Subtitles, metadata, descriptions |
| **Muted Ink** | `--mg-ink-muted` | `#645E57` | `#8C8694` | Captions, timestamps, minor labels |
| **Primary Accent** | `--mg-accent-primary` | `#B83718` *(Deep Ember)* | `#E85D35` *(Ember Coral)* | Spark outer flame, primary CTAs, focus |
| **Accent Hover / Active** | `--mg-accent-hover` / `active` | `#9C2D12` / `#80230D` | `#F07854` / `#F59275` | Interactive pointer feedback |
| **On-Accent Ink** | `--mg-ink-on-accent` | `#F7F4EE` | `#0D0C0F` | Text on solid accent fills (`>= 5.32:1`) |
| **Solar Core (Mark)** | `--mg-accent-solar` | `#F0A824` *(Amber Core)* | `#F7C844` *(Solar Core)* | Spark inner core (`#F7C844` = `12.35:1` on `#0D0C0F`) |
| **Solar Text (AA Gold)** | `--mg-accent-solar-text` | `#966206` *(AA text gold)* | `#F7C844` *(Solar Core)* | Gold text on canvas (`>= 4.73:1` light, `12.35:1` dark) |
| **Semantic Pass (UI Only)** | `--mg-status-pass-fg` | `#1E6C5F` *(Deep Verdigris)* | `#4AA896` *(Patinated Verdigris)* | 100% coverage & `hsh-review` pass badges |
| **Semantic Warn** | `--mg-status-warn-fg` | `#8C5A08` | `#F7C844` | Caution states and non-blocking notices |
| **Semantic Danger** | `--mg-status-danger-fg` | `#A62626` | `#F06A6A` | Failures, denials, destructive confirms |

### Verified WCAG 2.1 Contrast Matrix (`tokens/contrast-audit.json`)
| Pair (Foreground on Background) | Light Ratio | Dark Ratio | Requirement | Status |
| :--- | :--- | :--- | :--- | :--- |
| `ink.primary` on `surface.canvas` | `17.00:1` | `17.45:1` | `>= 7.0:1` (AAA) | PASS |
| `ink.primary` on `surface.elevated` | `15.81:1` | `16.49:1` | `>= 7.0:1` (AAA) | PASS |
| `ink.primary` on `surface.recessed` | `14.57:1` | `15.66:1` | `>= 7.0:1` (AAA) | PASS |
| `ink.secondary` on `surface.canvas` | `6.62:1` | `7.22:1` | `>= 4.5:1` (AA) | PASS |
| `ink.secondary` on `surface.elevated` | `6.15:1` | `6.82:1` | `>= 4.5:1` (AA) | PASS |
| `ink.muted` on `surface.canvas` | `5.83:1` | `5.53:1` | `>= 4.5:1` (AA) | PASS |
| `ink.muted` on `surface.recessed` | `5.00:1` | `4.96:1` | `>= 4.5:1` (AA) | PASS |
| `accent.primary` on `surface.canvas` | `5.32:1` | `5.62:1` | `>= 4.5:1` (AA) | PASS |
| `accent.primary` on `surface.elevated` | `4.94:1` | `5.31:1` | `>= 4.5:1` (AA) | PASS |
| `accent.primary` on `surface.recessed` | `4.55:1` | `5.04:1` | `>= 4.5:1` (AA) | PASS |
| `ink.onAccent` on `accent.primary` | `5.32:1` (`#F7F4EE` on `#B83718`) | `5.62:1` (`#0D0C0F` on `#E85D35`) | `>= 4.5:1` (AA) | PASS |
| `accent.solarText` on `surface.canvas` | `4.73:1` | `12.35:1` | `>= 4.5:1` (AA) | PASS |
| `ink.primary` on `accent.solar` (Light Eyes) | `9.18:1` (`#131215` on `#F0A824`) | `N/A` | `>= 7.0:1` (AAA) | PASS |
| `status.pass.fg` on `surface.canvas` | `5.68:1` | `6.81:1` | `>= 4.5:1` (AA) | PASS |
| `status.pass.text` on `surface.recessed` | `4.87:1` | `6.11:1` | `>= 4.5:1` (AA) | PASS |
| `status.warn.text` on `surface.recessed` | `4.58:1` | `11.09:1` | `>= 4.5:1` (AA) | PASS |
| `status.danger.text` on `surface.recessed` | `5.60:1` | `5.82:1` | `>= 4.5:1` (AA) | PASS |
| `border.interactive` on `surface.recessed` | `3.32:1` | `3.64:1` | `>= 3.0:1` (UI) | PASS |

**Important Implementation Rule**: On dark-mode filled Ember Coral buttons (`#E85D35`), always pair with **Carbon Obsidian (`#0D0C0F`)** text (`5.62:1`). White `#FFFFFF` on `#E85D35` fails AA body/button text contrast.

---

## 7. Non-T1/T9 Typography Stack & `0px` Pixel-Architectural Geometry

To eliminate `T1`/`T9` Google-shelf slop (*Inter, Space Grotesk, Sora, Fraunces, Clash Display, General Sans, JetBrains Mono*), Magitech pairs a crisp neo-grotesque display/UI stack with an engineered technical mono reserved strictly for genuine data.

- **Display & UI Sans (`--mg-font-display`, `--mg-font-sans`)**:
  `'Söhne', 'Switzer', 'Adwaita Sans', 'Nimbus Sans', system-ui, sans-serif`
  - Licensed primary: **Söhne** (Klim Type Foundry) or **Switzer** (Fontshare self-hosted).
  - Verified Linux/OS fallbacks: **Adwaita Sans**, **Nimbus Sans**, `system-ui`.
- **Technical Monospace (`--mg-font-mono`)**:
  `'Berkeley Mono', 'iA Writer Mono S', 'Adwaita Mono', ui-monospace, monospace`
  - Primary: **Berkeley Mono** (U.S. Graphics Company); verified fallbacks **iA Writer Mono S**, **Adwaita Mono**.
  - **Strict `T4` Rule**: Monospace is ONLY for CLI commands (`uv run mth run ...`), JSONL event names (`turn/*`, `tools/pre-execute`), `sha256:` digests, package names, hex codes, and tabular telemetry. Never set decorative eyebrows, marketing captions, or copyright lines in monospace to fake a "developer aesthetic."
- **Pixel-Architectural Geometry**: All containers, cards, buttons, and inputs use **`0px` corner radii** (`--mg-radius-none: 0px`) and **`8u` modular spacing** (`4px` half-step, `8px` base unit, `24px`, `32px`, `48px`, `64px`, `80px`, `96px`, `128px`) echoing Spark's `16x16` integer grid.

---

## 8. Endorsed Sub-Brand Architecture

Magitech operates as an **endorsed parent brand** across three architectural layers. Sub-brands share Spark's `8u` pixel-grid geometry, tonal palette, and type hierarchy rather than creating unrelated mascots or rainbow app tiles (`K12`/`K24`).

| Layer | Canonical Repo / Name | CLI / Package IDs | Endorsed Role & Lockup Rule |
| :--- | :--- | :--- | :--- |
| **Parent** | **Magitech** (`magitech-ai`) | Organization | Master Spark mark + `MAGITECH` wordmark |
| **L1: Kernel** | **`animas`** *(historical: `anima`)* | `animas` | Standalone async micro-kernel (`Context`, `Service`, `Fiber`, `ctx.effect`, 5 event modes). Lockup: `[Spark] magitech / animas` |
| **L1: Runtime** | **`magitech-harness`** | `mth`, `magitech`, `magitech-harness` | Composable agent runtime (`ctx.sessions`, `ctx.tools`, `ctx.llm`, `ctx.agent_loop`). Lockup: `[Spark] magitech / mth` |
| **L1: Catalog** | **`mth-plugins`** | `mth-plugins` | Portable marketplace components (`manifest.json`, `index.json`) mounted via `apply(ctx)` |
| **L2: Agent** | **`home-swe-home`** | `home-swe-home`, `hsh`, `hsh-review`, `hsh-improve`, `hsh-audit`, `hsh-gate` | Coding agent with Docker sandboxing and independent `audit`-branch reviewer. Lockup: `[Spark] magitech / hsh` |
| **L2: Steering** | **`agents-home`** | `agents-home` | Shared `AGENTS.md`, skills, OKF knowledge bundles, and cross-repo scripts |
| **L2: Research** | **`agents-home-pattern`** | `agents-home-pattern` | Exploratory, non-normative field-note repository |
| **L3: Voice I/O** | **`voice_io`** | `voice-io` | Offline CPU-only bidirectional `SpeechToText` and `TextToSpeech` (`VoiceIO`) SDK and CLI |
| **L3: Device** | **`Pymordial`** | `pymordial` | Platform-agnostic automation contracts (`Controller`, `App`, `Element`, `Device`) |
| **L3: Emulator** | **`PymordialBlue`** | `pymordialblue` | BlueStacks Android emulator implementation (`PyAV`, OCR, template matching) |
| **L3: Fleet** | **`PymordialDroid`** | `pymordialdroid` | Physical/wireless Android device fleet automation and `scrcpy` streaming TUI |
| **L3: Engine** | **`typesafe-sdk-godot`** | `typesafe-sdk-godot` | Godot 4.7 type-safe SDK maintaining Python/HTTP API parity |

### Sub-Brand Rules
1. Preserve exact casing (`Magitech`, `animas`, `magitech-harness` / `mth`, `home-swe-home` / `hsh`, `voice_io` / `voice-io`, `Pymordial`, `PymordialBlue`, `PymordialDroid`, `mth-plugins`, `agents-home`).
2. Endorsed sub-brand graphics derive from the parent `8u` pixel grid (`final/collateral/subbrands/`) and preserve `>= 4.5:1` foreground contrast in both light and dark README contexts.

---

## 9. Copy-Paste GitHub `<picture>` Dark/Light README Markup

Use `<picture>` with `(prefers-color-scheme: dark)` and `(prefers-color-scheme: light)` so GitHub automatically renders the calibrated surface variant without contrast loss or halo artifacts:

```html
<p align="center">
  <picture>
    <source
      media="(prefers-color-scheme: dark)"
      srcset="final/logos/magitech-lockup-horizontal-dark.svg"
    />
    <source
      media="(prefers-color-scheme: light)"
      srcset="final/logos/magitech-lockup-horizontal-light.svg"
    />
    <img
      alt="Magitech"
      src="final/logos/magitech-lockup-horizontal-light.svg"
      width="420"
    />
  </picture>
</p>
```

For wide repository README headers (`1200x300`), swap `srcset` to `final/collateral/readme-banner-dark.svg` and `final/collateral/readme-banner-light.svg` (`width="100%"`), keeping the `alt` attribute exact (`Magitech` or the canonical product name) and surrounding prose free of AI hype.

The README banner carries only the Spark lockup, the short social/banner line, and the primary statement. It deliberately has **no architecture-stack ledger**: that taxonomy goes stale as sub-brands are added (§8), the coverage line is conditional (§2), and the richer ecosystem ledger already lives in `final/collateral/github-social-preview.svg`. Keep the banner clean when revising it; do not reintroduce a project list or spec card.
