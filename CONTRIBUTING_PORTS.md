# Submitting a Community Port to PS5RecompHub

`PS5RecompHub` supports third-party **Community Ports** alongside official Cloudiny ports. Community ports appear with a distinct **`Community · by @author`** badge on both the web catalog and inside `PS5RecompHub` (with a one-time third-party notice before opening).

---

## Strict Requirements (Anti-DMCA & Safety Gate)

Every Pull Request is automatically checked by CI (`validate-ports.yml`) and manually reviewed before merging. Submissions failing **any** requirement below will be rejected:

1. **PR Scope:** Modify **`data/community_ports.json` ONLY**. Never edit `data/ports.json`, website HTML/JS, or workflows.
2. **Zero Copyrighted Assets or Keys (Zero Tolerance):**
   - Your repository tree, release notes, and release assets must contain **ZERO** game dumps (`exefs/`, `romfs/`, `.nsp`, `.xci`, `.nsz`, `.xcz`, `.nup`, `.nca`, `romfs.bin`), encryption keys (`prod.keys`, `title.keys`), pre-built PS5 game binaries (`eboot.bin`, `ent_table.bin`, `.ffpkg`), or precompiled shaders (`.spv`, `shader-cache.pack`).
   - Never link to ROM sites, piracy hosts, or key downloads. Engines must strictly accept user-owned, already-decrypted dumps.
3. **Open-Source License:** Your GitHub repository must be public and include an OSI-approved open-source `LICENSE` (e.g. `GPL-3.0-or-later`, `MIT`, `BSD-2-Clause`, `BSD-3-Clause`, `Apache-2.0`).
4. **Headless `PS5RecompHub` Contract:**
   - Implement the [PS5RecompHub Port Engine Specification](https://github.com/Cloudiny/ps5-recomp-windows/blob/main/docs/PORT_CONTRACT.md) with `"has_gui": false` and all 5 mandatory graphics/HUD defaults (`default_res`, `default_fps_cap`, `default_framegen`, `default_fps_hud`, `default_hud_pos`).
   - Publish a GitHub Release (`/releases/latest`) containing a `*-linux-x64.AppImage` **and** a matching `.AppImage.sha256` sidecar. (No `.exe`, `.msi`, `.bat`, or `.sh` installers in releases.)
5. **Unique Identifiers:** Your `id`, `title_id` (`PPSAxxxxx`), `repo`, and `data_slug` must not collide with any official or existing community port.
6. **Optional Gameplay Video (`youtube_id`) & Codeberg Mirror (`fallback_repo`):**
   - Set `"youtube_id": "<11-char YouTube video ID>"` to display a real PS5 hardware gameplay preview thumbnail and embedded player on both the web catalog and `PS5RecompHub`.
   - If you also mirror your releases on Codeberg, set `"fallback_repo": "owner/repo"` (which is also audited by the same anti-DMCA & SHA-256 validator) so `PS5RecompHub` can fall back automatically if GitHub is unreachable.
7. **Bundled Hub Software & New Dependencies:**
   - `PS5RecompHub` bundles `clang-20`/`lld-20`, `gcc-13`/`g++-13`, `make`, `ninja`, `ps5-kit-v1`, `glslang-tools`, `libvulkan-dev`, `libopus-dev`, `glslang-dev`, `libshaderc-dev`, `libvulkan-memory-allocator-dev`, `.NET 10.0` (`dotnet`), `zstd`, `p7zip-full`, and Python 3.12 (`capstone`, `lz4`, `numpy`, `Pillow`).
   - **If your port requires ANY new dependency or tool not included in the Hub**, you **MUST** open an issue on [`Cloudiny/ps5-recomp-windows`](https://github.com/Cloudiny/ps5-recomp-windows/issues) first so it can be reviewed and added to the shared runtime before your PR is merged.

---

## PS5RecompHub v1.0.0 Universal `eboot.bin` Contract

Starting with **PS5RecompHub v1.0.0** (both Desktop Hub and native PS5 `RecompHubNative`), every port repository (`port_config.json`) and catalog entry declares how its dump-free `eboot.bin` runtime is resolved so the web catalog, desktop Hub, and native PS5 Hub speak one exact contract:

| Field | Required | Values / Format | Description |
|---|---|---|---|
| `source_platform` | **Yes** | `"SW"` or `"SW2"` | Source console generation (`"SW"` = Switch 1, `"SW2"` = Switch 2). |
| `eboot_source` | **Yes** | `"universal"` or `"custom"` | `"universal"` selects a shared dump-free PS5RecompHub universal `eboot.bin` runtime; `"custom"` indicates the port provides its own custom or merged universal `eboot.bin`. |
| `universal_eboot` | **Yes** | `"ps5recomphub_*"` or `"custom"` | Exact neutral universal runtime ID when `eboot_source` is `"universal"`, or `"custom"` when `eboot_source` is `"custom"`. |
| `universal_eboot_min_version` | **Yes** | `"1.0.0"` | Minimum compatible PS5RecompHub Universal `eboot.bin` contract version. |
| `custom_eboot_url` | Optional (`custom`) | `"https://..."` | Direct HTTPS release asset URL for a dump-free custom/merged universal `eboot.bin` (if not bundled in the Dev `.zip` / release asset). |
| `custom_eboot_sha256` | Optional (`custom`) | `"<64-char hex>"` | Lowercase SHA-256 checksum matching `custom_eboot_url`. |

### Supported Shared Universal Runtime IDs (`"eboot_source": "universal"`)

| `universal_eboot` ID | Reference Ports / Runtime Family |
|---|---|
| `"ps5recomphub_nxrt"` | `xc3n2`, `fefw`, `m4b`, `smpj`, `yosh` (shared `nxrt` runtime) |
| `"ps5recomphub_las"` | `dkb`, `totk` |
| `"ps5recomphub_las_hwai"` | `hwai` |
| `"ps5recomphub_eow"` | `eow` |
| `"ps5recomphub_orbitals"` | `orbitals` |
| `"ps5recomphub_bayo2"` | `bayo2` |
| `"ps5recomphub_bayo3"` | `bayo3` |

### Custom or Merged Universal `eboot.bin` (`"eboot_source": "custom"`)

If your port requires a custom or merged universal `eboot.bin` that is not covered by one of the shared `ps5recomphub_*` runtimes:

```json
{
  "source_platform": "SW2",
  "eboot_source": "custom",
  "universal_eboot": "custom",
  "universal_eboot_min_version": "1.0.0",
  "custom_eboot_url": "https://github.com/YourHandle/mygame-ps5-recomp/releases/download/v1.0.0/mygame-universal-eboot.bin",
  "custom_eboot_sha256": "0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef"
}
```

Alternatively, you may bundle the dump-free custom/merged universal `eboot.bin` inside your Dev `.zip` / release asset and leave `"custom_eboot_url"` and `"custom_eboot_sha256"` empty (`""`). Custom `eboot.bin` binaries must remain strictly dump-free (no copyrighted game code, RomFS, ExeFS, keys, or shaders).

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
  "default_res": "2560x1440",
  "default_fps_cap": 60,
  "default_framegen": "off",
  "default_fps_hud": true,
  "default_hud_pos": "top_right",
  "supports_framegen": false,
  "supports_fps_hud": true,
  "supports_hud_position": true,
  "supports_mods": false,
  "gamebanana_game_id": 0,
  "status": "playable",
  "resolution": "1440p",
  "fps": "60 FPS",
  "accent": "#0ea5e9",
  "accent2": "#f5c542",
  "badges": ["60fps", "ffpkg", "builders"],
  "highlights_en": [
    "Native PS5 static recompilation verified on real hardware at 1440p 60 FPS",
    "Offline pre-compiled SPIR-V shader cache and DualSense support",
    "Headless PS5RecompHub engine with loose files & .ffpkg support"
  ],
  "summary_en": "Community-maintained native PS5 static recompilation of My Example Game running at 1440p 60 FPS on real PS5 hardware."
}
```

---

## Local Validation Before Opening a PR

1. Test your headless `.AppImage` inside `PS5RecompHub` via `local_ports.json`.
2. Run the automated validator locally:
   ```bash
   python3 scripts/validate_community_ports.py --official data/ports.json --community data/community_ports.json --live
   ```
3. Open a Pull Request modifying only `data/community_ports.json`.
