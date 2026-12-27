# Submitting a Community Port to PS5RecompHub

`PS5RecompHub` supports third-party **Community Ports** alongside official Cloudiny ports. Community ports appear with a distinct **`Community · by @author`** badge on both the web catalog and inside `PS5RecompHub` (with a one-time third-party notice before opening).

---

## Strict Requirements (Anti-DMCA & Safety Gate)

Every Pull Request is automatically checked by CI (`validate-ports.yml`) against [`data/universal_eboots.json`](data/universal_eboots.json) and manually reviewed before merging. Submissions failing **any** requirement below will be rejected:

1. **PR Scope:** Modify **`data/community_ports.json` ONLY**. Never edit `data/ports.json`, `data/universal_eboots.json`, website HTML/JS, or workflows.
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
6. **Mandatory `author` & Gameplay Video Proof (`youtube_id`) + Optional Codeberg Mirror (`fallback_repo`):**
   - Set `"author": "YourGitHubHandle"` (non-empty; cannot spoof `"Cloudiny"`).
   - Set `"youtube_id": "<11-char YouTube video ID>"` (**strictly required for all `"status": "playable"` community ports**, and format-validated `^[A-Za-z0-9_-]{11}$` whenever present on any port) to display a real PS5 hardware gameplay preview thumbnail and embedded player on both the web catalog and `PS5RecompHub`.
   - If you also mirror your releases on Codeberg, set `"fallback_repo": "owner/repo"` (which is also audited by the same anti-DMCA & SHA-256 validator) so `PS5RecompHub` can fall back automatically if GitHub is unreachable.
7. **Bundled Hub Software & New Dependencies:**
   - `PS5RecompHub` bundles `clang-20`/`lld-20`, `gcc-13`/`g++-13`, `make`, `ninja`, `ps5-kit-v1`, `glslang-tools`, `libvulkan-dev`, `libopus-dev`, `glslang-dev`, `libshaderc-dev`, `libvulkan-memory-allocator-dev`, `.NET 10.0` (`dotnet`), `zstd`, `p7zip-full`, and Python 3.12 (`capstone`, `lz4`, `numpy`, `Pillow`).
   - **If your port requires ANY new dependency or tool not included in the Hub**, you **MUST** open an issue on [`Cloudiny/ps5-recomp-windows`](https://github.com/Cloudiny/ps5-recomp-windows/issues) first so it can be reviewed and added to the Hub toolchain before your PR is merged.

---

## PS5RecompHub v1.0.0 Expanded Port & Clean `eboot.bin` Contract

Starting with **PS5RecompHub v1.0.0** (both Desktop Hub and native PS5 `RecompHubNative`), every port repository (`port_config.json`) and catalog entry declares its exact author, media proof, scaling contract, RomFS layout, and dedicated clean `eboot.bin` runtime profile (`~20–33 MiB`, 0 game bytes, custom per-game PS5 menu & LSFG, Ed25519-signed) so the web catalog, desktop Hub, and native PS5 Hub enforce one consistent contract:

| Field | Required | Values / Format | Description |
|---|---|---|---|
| `author` | **Yes** | `"YourHandle"` | Non-empty maintainer handle (cannot spoof `"Cloudiny"`). |
| `repo` | **Yes** | `"owner/repo"` | Public GitHub repository (cannot be under `Cloudiny/` for community ports). |
| `youtube_id` | **Playable: Yes** | 11-char `[A-Za-z0-9_-]{11}` | Real PS5 gameplay video ID. Required for `"status": "playable"` community ports; format-checked whenever provided. |
| `source_platform` | **Yes** | `"SW"` or `"SW2"` | Source console generation (`"SW"` = Switch 1, `"SW2"` = Switch 2). |
| `eboot_source` | **Yes** | `"universal"` or `"custom"` | `"universal"` selects a clean dump-free PS5RecompHub runtime profile from `data/universal_eboots.json`; `"custom"` indicates the port ships its own dedicated clean `eboot.bin` (`~20–33 MiB`, 0 game bytes, custom PS5 menu & LSFG, Ed25519-signed). |
| `universal_eboot` | **Yes** | `"ps5recomphub_*"` or `"custom"` | Exact clean runtime profile ID from `data/universal_eboots.json` when `eboot_source` is `"universal"`, or `"custom"` when `eboot_source` is `"custom"`. |
| `universal_eboot_min_version` | Optional | `"1.0.0"` | Minimum compatible PS5RecompHub clean `eboot.bin` contract version (`X.Y.Z`). |
| `custom_eboot_url` | **Yes (`custom`)** | `"https://..."` | Direct HTTPS release asset URL for a dedicated clean dump-free `eboot.bin` (0 game bytes, Ed25519-signed). |
| `custom_eboot_sha256` | **Yes (`custom`)** | `"<64-char hex>"` | Lowercase 64-char SHA-256 checksum matching `custom_eboot_url`. |
| `default_res` | **Yes** | `"1280x720"`, `"1920x1080"`, `"2560x1440"`, `"3840x2160"` | Output display resolution on PS5 HDMI. |
| `default_render_res` | **Yes** | `"WxH"` (e.g. `"2560x1440"`) | Internal render target resolution before upscaling. Must equal `default_res` when `default_upscaler` is `"native"`/`"none"`, and must be strictly lower than `default_res` when using an active upscaler (`"fsr1"`, `"fsr"`, `"taau"`, etc.). |
| `default_upscaler` | **Yes** | `"native"`, `"none"`, `"fsr1"`, `"fsr"`, `"taau"`, `"nis"` | Default upscaler; must be supported by the selected `universal_eboot` runtime. |
| `scaling_mode` | **Yes** | `"native_4k"`, `"native_1440p"`, `"native_1080p"`, `"fsr_1440p_to_4k"`, `"fsr_1080p_to_4k"`, `"fsr_1080p_to_1440p"`, `"taau_1440p_to_4k"`, `"taau_1080p_to_4k"`, `"custom"` | Canonical scaling contract validated against `default_res`, `default_render_res`, and `default_upscaler`. |
| `romfs_mode` | **Yes** | `"loose"` or `"nup"` | Expected decrypted RomFS layout (`"loose"` directories or `".nup"`/`.nx` container). Must be in the selected runtime's `romfs_modes_supported`. |

### Why Clean Per-Port `eboot.bin` Profiles Differ

Each `ps5recomphub_*` binary is compiled from a specific static runtime codebase (`C++20` or `C11`), ABI descriptor struct, media codec set, service table, and memory budget — **with zero lifted game symbols, 0 game bytes, and 0 `PT_TLS`**. Choosing the wrong runtime profile causes missing services (`chat:u`, `hwopus`), unsupported upscalers (`taau`), missing FrameGen (`FG2X`), or rejected `.nup` RomFS loading.

The authoritative machine-readable registry lives in [`data/universal_eboots.json`](data/universal_eboots.json):

| `universal_eboot` ID | Asset (`version`) | Size | ABI / Language | Graphics & Upscalers | FrameGen | Video / Audio Codecs | RomFS Modes | INI Pattern | Special Services & Memory Profile |
|---|---|---|---|---|---|---|---|---|---|
| `ps5recomphub_nxrt` | `ps5recomphub-runtime-nxrt.eboot.bin` (`1.0.0`) | `32.6 MiB` | `NxrtGameDescriptorV1` / `C++20` | Mesa RADV Vulkan 1.3 + SPIR-V 1.3 (`native`, `none`, `fsr`, `fsr1`, `taau`) | `false` | `dav1d AV1`, `FFmpeg H.264`, `libvpx VP8/VP9` / `AudioOut 48kHz`, `opus` | `loose`, `nup` | `<slug>.ini` | `sm`, `nvn`, `fs`, `hid`, `nro_loader_139`, `in_map_region_wide` · DMEM thread stacks + 256 MiB tex pool + 16 MiB VMA |
| `ps5recomphub_las` | `ps5recomphub-runtime-las.eboot.bin` (`1.0.0`) | `27.5 MiB` | `LasGameDescriptorV1` / `C11` | Mesa RADV Vulkan + FSR1 + SPIR-V (`native`, `none`, `fsr`, `fsr1`) | `false` | `libvpx VP9`, `host` / `AudioOut 48kHz` | `loose` | `dkb.ini` / `totk.ini` (`ps5_cfg_ver=2`) | `sm`, `nvn`, `fs`, `hid`, `las_rt_game_version` · Patched RADV + Title Heap + stock emutls |
| `ps5recomphub_las_hwai` | `ps5recomphub-runtime-las-hwai.eboot.bin` (`1.0.0`) | `25.7 MiB` | `LasGameDescriptorV1` / `C11` | Mesa RADV Vulkan + FSR1 + SPIR-V (`native`, `none`, `fsr`, `fsr1`) | `false` | `host` / `hwopus`, `AudioOut 48kHz` | `loose` | `hwaoi.ini` | `sm`, `nvn`, `fs`, `hid`, `chat:u`, `hwopus`, `IpcDomain` · Patched RADV + Title Heap + stock emutls |
| `ps5recomphub_eow` | `ps5recomphub-runtime-eow.eboot.bin` (`1.0.0`) | `23.6 MiB` | `EowGameDescriptorV1` / `C11` | Mesa RADV Vulkan + FSR1 + Offline SPIR-V pack (`native`, `none`, `fsr`, `fsr1`) | `false` | `libvpx VP9 WebM` / `AudioOut 48kHz` | `loose` | `eowrecomp.ini` | `sm`, `nvn`, `fs`, `hid`, `tri_rod_overlay` · Zero-VFS-stall cache + stock emutls |
| `ps5recomphub_orbitals` | `ps5recomphub-runtime-orbitals.eboot.bin` (`1.0.0`) | `19.8 MiB` | `OrbitalsGameDescriptorV1` / `C11` | Mesa RADV Vulkan + UE5 + FG2X (`native`, `none`, `fsr`, `fsr1`, `taau`) | **`true`** | `host` / `AudioOut 48kHz` | `loose` | `Orbitals.ini` | `sm`, `nvn`, `fs`, `hid`, `fg2x_framegen` · UE5 shader & FG2X pacing |
| `ps5recomphub_bayo2` | `ps5recomphub-runtime-bayo2.eboot.bin` (`1.0.0`) | `19.8 MiB` | `Bayo2GameDescriptorV1` / `C11` | Mesa RADV Vulkan + Native 4K / FSR1 (`native`, `none`, `fsr`, `fsr1`) | `false` | `host` / `AudioOut 48kHz`, `opus` | `loose` | `bayo2.ini` | `sm`, `nvn`, `fs`, `hid` · Low-overhead C runtime |
| `ps5recomphub_bayo3` | `ps5recomphub-runtime-bayo3.eboot.bin` (`1.0.0`) | `25.8 MiB` | `Bayo3GameDescriptorV1` / `C11` | Mesa RADV Vulkan + FSR1 / Native 4K (`native`, `none`, `fsr`, `fsr1`) | `false` | `host` / `AudioOut 48kHz`, `opus` | `loose` | `bayo3.ini` | `sm`, `nvn`, `fs`, `hid` · Extended DMEM budget |

### Dedicated Clean Per-Port `eboot.bin` (`"eboot_source": "custom"`)

If your port ships its own dedicated clean `eboot.bin` (`~20–33 MiB`, 0 game bytes, custom per-game PS5 menu & LSFG, Ed25519-signed) rather than one of the seven baseline `ps5recomphub_*` runtime profiles, you **must** host the dump-free binary over `https://` and provide its lowercase 64-character SHA-256 checksum:

```json
{
  "source_platform": "SW2",
  "eboot_source": "custom",
  "universal_eboot": "custom",
  "universal_eboot_min_version": "1.0.0",
  "custom_eboot_url": "https://github.com/YourHandle/mygame-ps5-recomp/releases/download/v1.0.0/mygame-eboot.bin",
  "custom_eboot_sha256": "0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef"
}
```

Dedicated per-port `eboot.bin` binaries must remain strictly dump-free (0 game bytes, no copyrighted game code, RomFS, ExeFS, keys, `PT_TLS`, or shaders) and Ed25519-signed.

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
  "youtube_id": "dQw4w9WgXcQ",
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
  "eboot_source": "universal",
  "universal_eboot": "ps5recomphub_nxrt",
  "universal_eboot_min_version": "1.0.0",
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

---

## Local Validation Before Opening a PR

1. Test your headless `.AppImage` inside `PS5RecompHub` via `local_ports.json`.
2. Run the automated validator locally:
   ```bash
   PYTHONPATH=scripts python3 -m unittest scripts/test_validate_community_ports.py
   python3 scripts/validate_community_ports.py --official data/ports.json --community data/community_ports.json --runtimes data/universal_eboots.json --live
   ```
3. Open a Pull Request modifying only `data/community_ports.json`.
