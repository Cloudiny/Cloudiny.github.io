# Submitting a Community Port to PS5RecompHub

`PS5RecompHub` supports third-party **Community Ports** alongside official Cloudiny ports. Community ports appear with a distinct **`Community · by @author`** badge on both the web catalog and inside `PS5RecompHub` (with a one-time third-party notice before opening).

---

## Strict Requirements (Anti-DMCA & Safety Gate)

Every Pull Request is automatically checked by CI (`validate-ports.yml`) and manually reviewed before merging. Submissions failing **any** requirement below will be rejected:

1. **PR Scope:** Modify **`data/community_ports.json` ONLY**. Never edit `data/ports.json`, website HTML/JS, or workflows.
2. **Zero Copyrighted Assets or Keys (Zero Tolerance):**
   - Your repository tree, release notes, and release assets must contain **ZERO** game dumps (`exefs/`, `romfs/`, `.nsp`, `.xci`, `.nsz`, `.xcz`, `.nup`, `.nca`, `romfs.bin`), encryption keys (`prod.keys`, `title.keys`), pre-built PS5 game binaries (`eboot.bin`, `ent_table.bin`, `.ffpkg`), or precompiled shaders (`.spv`, `shader-cache.pack`).
   - Never link to ROM sites, piracy hosts, or key downloads. Never include private LAN IPs, private git hosts, or personal emails. Engines must strictly accept user-owned, already-decrypted dumps.
3. **Open-Source License:** Your GitHub repository must be public and include an OSI-approved open-source `LICENSE` (e.g. `GPL-3.0-or-later`, `MIT`, `BSD-2-Clause`, `BSD-3-Clause`, `Apache-2.0`).
4. **Headless `PS5RecompHub` Contract:**
   - Implement the [PS5RecompHub Port Engine Specification](https://github.com/Cloudiny/ps5-recomp-windows/blob/main/docs/PORT_CONTRACT.md) with `"has_gui": false` and all mandatory display/scaling/HUD defaults (`default_res`, `default_render_res`, `default_upscaler`, `scaling_mode`, `romfs_mode`, `default_fps_cap`, `default_framegen`, `default_fps_hud`, `default_hud_pos`).
   - Publish a GitHub Release (`/releases/latest`) containing a `*-linux-x64.AppImage` **and** a matching `.AppImage.sha256` sidecar. (No `.exe`, `.msi`, `.bat`, or `.sh` installers in releases.)
5. **ShadowMount+ Unique Title ID & Identifiers Rule:**
   - Every port must declare a globally unique `title_id` (`PPSAxxxxx`), `id`, `repo`, and `data_slug` across both `data/ports.json` and `data/community_ports.json`.
   - **ShadowMount+ Safety:** Duplicate `title_id` values cause UFS2 `.ffpkg` and `/homebrew/<TITLE_ID>` mount collisions on real PS5 hardware and are strictly rejected by the validator.
6. **Mandatory `author` & Gameplay Video Proof (`youtube_video_id`) + Optional Codeberg Mirror (`fallback_repo`):**
   - Set `"author": "YourGitHubHandle"` (non-empty; cannot spoof `"Cloudiny"`).
   - Set `"youtube_video_id": "<11-char YouTube video ID>"` (11-character YouTube video ID matching `^[A-Za-z0-9_-]{11}$`, or `false` to omit the preview video on WIP entries; `youtube_id` remains accepted as a legacy alias). **Strictly required for all `"status": "playable"` community ports** to display a real PS5 hardware gameplay preview thumbnail and embedded player on both the web catalog and `PS5RecompHub`.
   - If you also mirror your releases on Codeberg, set `"fallback_repo": "owner/repo"` (which is also audited by the same anti-DMCA & SHA-256 validator) so `PS5RecompHub` can fall back automatically if GitHub is unreachable.
7. **Bundled Hub Software & New Dependencies:**
   - `PS5RecompHub` bundles `clang-20`/`lld-20`, `gcc-13`/`g++-13`, `make`, `ninja`, `ps5-kit-v1`, `glslang-tools`, `libvulkan-dev`, `libopus-dev`, `glslang-dev`, `libshaderc-dev`, `libvulkan-memory-allocator-dev`, `.NET 10.0` (`dotnet`), `zstd`, `p7zip-full`, and Python 3.12 (`capstone`, `lz4`, `numpy`, `Pillow`).
   - **If your port requires ANY new dependency or tool not included in the Hub**, you **MUST** open an issue on [`Cloudiny/ps5-recomp-windows`](https://github.com/Cloudiny/ps5-recomp-windows/issues) first so it can be reviewed and added to the Hub toolchain before your PR is merged.

---

## PS5RecompHub v1.0.0 Expanded Port & Dedicated Clean `eboot.bin` Contract

Starting with **PS5RecompHub v1.0.0** (both Desktop Hub and native PS5 `RecompHubNative`), every port repository (`port_config.json`) and catalog entry declares its exact author, media proof, scaling contract, RomFS layout, and dedicated clean `ps5recomphub-runtime-<slug>.eboot.bin` binary (`~20–33 MiB`, **0 lifted game symbols**, **0 game bytes**, **0 `PT_TLS`**, valid signed FSELF, custom per-game PS5 menu/palette/LSFG) so the web catalog, desktop Hub, and native PS5 Hub enforce one consistent contract:

| Field | Required | Values / Format | Description |
|---|---|---|---|
| `author` | **Yes** | `"YourHandle"` | Non-empty maintainer handle (cannot spoof `"Cloudiny"`). |
| `repo` | **Yes** | `"owner/repo"` | Public GitHub repository (cannot be under `Cloudiny/` for community ports). |
| `youtube_video_id` | **Playable: Yes** | 11-char `[A-Za-z0-9_-]{11}` or `false` | Real PS5 gameplay video ID (11-character YouTube video ID, or `false` to omit the preview video; `youtube_id` remains accepted as a legacy alias). Required for `"status": "playable"` community ports; format-checked whenever provided. |
| `source_platform` | **Yes** | `"SW"` or `"SW2"` | Source console generation (`"SW"` = Switch 1, `"SW2"` = Switch 2). |
| `eboot_source` | **Yes** | `"custom"` | Dedicated clean per-port `ps5recomphub-runtime-<slug>.eboot.bin` (`~20–33 MiB`, 0 lifted game symbols, 0 game bytes, 0 `PT_TLS`, valid signed FSELF, custom per-game PS5 menu/palette/LSFG). |
| `custom_eboot_url` | **Yes** | `"https://..."` | Direct HTTPS release asset URL for the port's dedicated clean `ps5recomphub-runtime-<slug>.eboot.bin`. |
| `custom_eboot_sha256` | **Yes** | `"<64-char hex>"` | Lowercase 64-char SHA-256 checksum matching `custom_eboot_url`. |
| `default_res` | **Yes** | `"1280x720"`, `"1920x1080"`, `"2560x1440"`, `"3840x2160"` | Output display resolution on PS5 HDMI. |
| `default_render_res` | **Yes** | `"WxH"` (e.g. `"2560x1440"`) | Internal render target resolution before upscaling. Must equal `default_res` when `default_upscaler` is `"native"`/`"none"`, and must be strictly lower than `default_res` when using an active upscaler (`"fsr1"`, `"fsr"`, `"taau"`, etc.). |
| `default_upscaler` | **Yes** | `"native"`, `"none"`, `"fsr1"`, `"fsr"`, `"taau"`, `"nis"` | Default upscaler supported by the port's dedicated `eboot.bin`. |
| `scaling_mode` | **Yes** | `"native_4k"`, `"native_1440p"`, `"native_1080p"`, `"fsr_1440p_to_4k"`, `"fsr_1080p_to_4k"`, `"fsr_1080p_to_1440p"`, `"taau_1440p_to_4k"`, `"taau_1080p_to_4k"`, `"custom"` | Canonical scaling contract validated against `default_res`, `default_render_res`, and `default_upscaler`. |
| `romfs_mode` | **Yes** | `"loose"` or `"nup"` | Expected decrypted RomFS layout (`"loose"` directories or `".nup"`/`.nx` container). |

### Dedicated Clean `eboot.bin` Contract (Per-Port)

- **Dedicated Per-Port Binary:** Every port ships its own dedicated clean `ps5recomphub-runtime-<slug>.eboot.bin` (`~20–33 MiB`, **0 lifted game symbols**, **0 game bytes**, **0 `PT_TLS`**, valid signed FSELF, custom per-game PS5 menu/palette/LSFG).
- **Local Dev Testing → Ed25519 Signed Distribution:** Developers test locally via `+ Upload Dev Port (.zip)` (`DEV` badge, ShadowMount+ Title ID collision guard), then submit a PR; once hardware-verified, the Hub signs `runtimes_manifest.json` + `SHA256SUMS.txt` with **Ed25519** so end users get **1-click Build PS5** & **2s Fast Updates** safely.
- **Clean-Room Invariant:** Dedicated per-port `eboot.bin` binaries must remain strictly dump-free (0 game bytes, 0 lifted game symbols, no copyrighted game code, RomFS, ExeFS, keys, `PT_TLS`, or shaders) and hosted over `https://` with a lowercase 64-char SHA-256 checksum:

```json
{
  "source_platform": "SW2",
  "eboot_source": "custom",
  "custom_eboot_url": "https://github.com/YourHandle/mygame-ps5-recomp/releases/download/v1.0.0/ps5recomphub-runtime-mygame.eboot.bin",
  "custom_eboot_sha256": "0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef"
}
```

### Hardware-Verified PR Proof `.zip`

Before submitting your Pull Request, export and attach the hardware-verified **PR Proof `.zip`** generated by `PS5RecompHub` on real PS5 hardware (confirming `port_config.json` v1.0.0 contract resolution, live PS5 boot/gameplay telemetry, and zero copyrighted assets).

---

## Example Entry (`data/community_ports.json`)

```json
{
  "id": "mygame",
  "title_id": "PPSA99500",
  "name": "My Example Game",
  "series": "Action / Adventure",
  "author": "YourGitHubHandle",
  "author_url": "https://github.com/YourGitHubHandle",
  "repo": "YourGitHubHandle/mygame-ps5-recomp",
  "fallback_repo": "YourGitHubHandle/mygame-ps5-recomp",
  "youtube_video_id": "dQw4w9WgXcQ",
  "data_slug": "mygame-ps5",
  "has_gui": false,
  "default_res": "3840x2160",
  "default_render_res": "2560x1440",
  "default_upscaler": "fsr1",
  "scaling_mode": "fsr_1440p_to_4k",
  "romfs_mode": "loose",
  "default_fps_cap": 60,
  "default_framegen": "off",
  "default_fps_hud": true,
  "default_hud_pos": "top_right",
  "supports_framegen": false,
  "supports_fps_hud": true,
  "supports_hud_position": true,
  "supports_mods": false,
  "gamebanana_game_id": 0,
  "source_platform": "SW2",
  "eboot_source": "custom",
  "custom_eboot_url": "https://github.com/YourGitHubHandle/mygame-ps5-recomp/releases/download/v1.0.0/ps5recomphub-runtime-mygame.eboot.bin",
  "custom_eboot_sha256": "0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef",
  "status": "playable",
  "resolution": "1440p → 4K FSR",
  "fps": "60 FPS",
  "accent": "#0ea5e9",
  "accent2": "#f5c542",
  "badges": ["60fps", "ffpkg", "builders"],
  "highlights_en": [
    "Native PS5 static recompilation verified on real hardware at 1440p -> 4K 60 FPS",
    "Offline pre-compiled SPIR-V shader cache and DualSense support",
    "Headless PS5RecompHub engine with loose files & .ffpkg support"
  ],
  "summary_en": "Community-maintained native PS5 static recompilation of My Example Game running at 1440p -> 4K 60 FPS on real PS5 hardware."
}
```

> **Note (`youtube_video_id`):** Use an 11-character YouTube video ID (e.g. `"dQw4w9WgXcQ"`), or `false` to omit the preview video (for `"status": "wip"` entries; `"status": "playable"` community ports require a valid 11-character video ID). Legacy `"youtube_id"` remains accepted as a backwards-compatible alias.

---

## Local Validation Before Opening a PR

1. Test your headless `.AppImage` inside `PS5RecompHub` via `local_ports.json`.
2. Run the automated validator locally:
   ```bash
   PYTHONPATH=scripts python3 -m unittest scripts/test_validate_community_ports.py
   python3 scripts/validate_community_ports.py --official data/ports.json --community data/community_ports.json --live
   ```
3. Open a Pull Request modifying only `data/community_ports.json`.
