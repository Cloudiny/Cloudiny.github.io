## Community Port Submission Checklist

> **Strict Policy:** Community PRs may **ONLY** modify `data/community_ports.json`. All PRs must pass automated schema, license, repository-tree, and anti-DMCA release checks AND manual maintainer review before merging.

- [ ] My PR **only** modifies `data/community_ports.json` (no changes to `data/ports.json`, `index.html`, or workflows).
- [ ] My repository is **public**, uses an **OSI-approved open-source license** (e.g. `GPL-3.0-or-later`, `MIT`, `BSD`), and follows the [PS5RecompHub Port Contract](https://github.com/Cloudiny/ps5-recomp-windows/blob/main/docs/PORT_CONTRACT.md).
- [ ] **Zero copyrighted assets / zero keys:** My repository and releases contain **NO** `.nsp`, `.xci`, `.nsz`, `.xcz`, `.nup`, `exefs/`, `romfs/`, `prod.keys`, `title.keys`, `eboot.bin`, `ent_table.bin`, `.ffpkg`, or precompiled `.spv`/`.pack` shaders.
- [ ] My latest GitHub Release attaches a **headless** (`"has_gui": false`) `*-linux-x64.AppImage` **and** a valid matching `.AppImage.sha256` sidecar.
- [ ] Tested locally inside `PS5RecompHub` using `local_ports.json` on real PS5 hardware (include brief test notes or PS5 capture link below).

### Port Details
- **Game / Title ID:** `PPSAxxxxx`
- **Repository:** `https://github.com/<owner>/<repo>`
- **Optional Codeberg Mirror (`fallback_repo`):** `owner/repo` *(optional)*
- **Optional PS5 Gameplay Video (`youtube_id`):** `<YouTube video ID>` *(optional — real PS5 capture)*
- **Real PS5 Hardware Verification Notes:** (e.g., PS5 Fat/Slim/Pro, resolution, FPS, audio, saves)
