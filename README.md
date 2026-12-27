# Cloudiny — Native PS5 Static Recompilation Hub

> Official showcase and compatibility index for **Cloudiny's** native PlayStation 5 (`x86_64-sie-ps5`) static recompilation ports, powered by the universal **PS5RecompHub** (Windows 10/11 & Linux).
>
> **Live Site:** `https://cloudiny.github.io` · **Bilingual UI (EN / ES)**

---

## PS5 Port Catalog

| Title ID | Game | Output / Target | Key Features | Repository |
|---|---|---|---|---|
| `PPSA99205` | **Bayonetta 2** | `1440p / 4K` · `60 FPS` | `v0.2.0` 100% on-PS5 (`PS5RecompHub v1.0.0`, dedicated clean `eboot.bin` — 0 game bytes, Ed25519-signed), smooth with & without optional Lossless LSFG, `.nup`/loose VFS, 26,299 SPIR-V shaders ([Gameplay](https://youtu.be/vd_h-Ui1Axc)) | [bayo2-ps5-recomp](https://github.com/Cloudiny/bayo2-ps5-recomp) |
| `PPSA99204` | **Bayonetta 3** | `1440p / 4K` · `60 FPS` | Umbran Control Deck, GameBanana Mods & DS4 prompts, `.ffpkg` | [bayo3-ps5-recomp](https://github.com/Cloudiny/bayo3-ps5-recomp) |
| `PPSA99203` | **The Legend of Zelda: Echoes of Wisdom** | `1080p / 1440p / 4K` · `60 FPS` | 59.9 FPS median, 1080p VP9 WebM, Tri-Rod Control Deck, `.ffpkg` | [eow-ps5-recomp](https://github.com/Cloudiny/eow-ps5-recomp) |
| `PPSA99202` | **Hyrule Warriors: Age of Imprisonment** | `1440p / 4K FSR` · `60 FPS` | 1440p Native & 1440p→4K FSR 1 @ 60 FPS (FG OFF), async FIFO submit, offline SPIR-V, DualSense & Control Deck, `.ffpkg` | [hwai-ps5-recomp](https://github.com/Cloudiny/hwai-ps5-recomp) |
| `PPSA99201` | **Orbitals** | `1080p / 1440p` · `30 FPS / 60 FG2X` | UE5 native on PS5, 2× Optical-Flow FrameGen, 2P split-screen, `.ffpkg` | [orb-ps5-recomp](https://github.com/Cloudiny/orb-ps5-recomp) |
| `PPSA99200` | **Donkey Kong Bananza** | `1440p / 4K FSR3` · `60 FPS Native` | Locked 1440p60 & ~55 FPS 4K FSR 3.1 Quality (FG OFF), optional 2x FG, per-user saves, `.ffpkg` | [dkb-ps5-recomp](https://github.com/Cloudiny/dkb-ps5-recomp) |
| `PPSA99199` | **The Legend of Zelda: Tears of the Kingdom** | `1440p / 4K Native` · `60 FPS` | True 4K60 Native, Zonai 5-Dir HUD (`L3+R3`), 38 PS5 Trophies, `.nup`/`.nx` & GameBanana Mods | [totk-ps5-recomp](https://github.com/Cloudiny/totk-ps5-recomp) |

---

## Adding a Future Port

Add one entry to [`data/ports.json`](data/ports.json) and push to `main` — GitHub Actions (`.github/workflows/pages.yml`) automatically redeploys `https://cloudiny.github.io`.

## Publishing to GitHub Pages

1. Create a public repository named **`Cloudiny.github.io`** under your `Cloudiny` GitHub account.
2. Push this repository to `main`:
   ```bash
   git remote add origin https://github.com/Cloudiny/Cloudiny.github.io.git
   git push -u origin main
   ```
3. In GitHub: **Settings → Pages → Source → GitHub Actions**. Your site will be live at **`https://cloudiny.github.io`**.

---

## Legal Notice

No game binaries, ROMs, RomFS assets, decryption keys, or proprietary firmware are hosted or distributed in any Cloudiny repository. Users must legally own and dump their own copies.
