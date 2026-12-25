#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Unit tests for strict community_ports.json anti-DMCA, schema, and live release validator."""

from __future__ import annotations

import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from typing import Any

from validate_community_ports import validate_catalog_files, validate_entry_live


def _valid_entry(**overrides: Any) -> dict[str, Any]:
    base: dict[str, Any] = {
        "id": "mariotennis",
        "title_id": "PPSA99501",
        "name": "Mario Tennis Fever",
        "series": "Sports",
        "author": "NikoruDev",
        "author_url": "https://github.com/NikoruDev",
        "repo": "NikoruDev/mtf-ps5-recomp",
        "data_slug": "mtf-ps5",
        "has_gui": False,
        "default_res": "2560x1440",
        "default_fps_cap": 60,
        "default_framegen": "off",
        "default_fps_hud": True,
        "default_hud_pos": "top_right",
        "supports_framegen": False,
        "supports_fps_hud": True,
        "supports_hud_position": True,
        "supports_mods": False,
        "gamebanana_game_id": 0,
        "status": "playable",
        "resolution": "1440p",
        "fps": "60 FPS",
        "accent": "#22c55e",
        "accent2": "#facc15",
        "badges": ["60fps", "ffpkg", "builders"],
        "highlights_en": [
            "Verified on real PS5 hardware at 1440p 60 FPS",
            "Offline SPIR-V shader cache and DualSense support",
        ],
        "summary_en": "Community-maintained native PS5 static recompilation verified on real PS5 hardware at 1440p 60 FPS.",
    }
    base.update(overrides)
    return base


class ValidateCommunityPortsTests(unittest.TestCase):
    def _run_static(self, community_entries: list[Any], official_entries: list[Any] | None = None) -> list[str]:
        official = official_entries or [
            {"id": "dkb", "title_id": "PPSA99200", "repo": "Cloudiny/dkb-ps5-recomp", "data_slug": "dkb-ps5"}
        ]
        with tempfile.TemporaryDirectory() as td:
            off_p = Path(td) / "ports.json"
            com_p = Path(td) / "community_ports.json"
            off_p.write_text(json.dumps(official), encoding="utf-8")
            com_p.write_text(json.dumps(community_entries), encoding="utf-8")
            return validate_catalog_files(off_p, com_p, live=False)

    def test_empty_and_valid_entry_pass(self) -> None:
        self.assertEqual(self._run_static([]), [])
        self.assertEqual(self._run_static([_valid_entry()]), [])

    def test_rejects_official_collision_and_cloudiny_spoof(self) -> None:
        errs_id = self._run_static([_valid_entry(id="dkb")])
        self.assertTrue(any("collides" in e for e in errs_id))

        errs_tid = self._run_static([_valid_entry(title_id="PPSA99200")])
        self.assertTrue(any("title_id" in e and "collides" in e for e in errs_tid))

        errs_spoof = self._run_static([_valid_entry(author="Cloudiny", repo="Cloudiny/mtf-ps5-recomp")])
        self.assertTrue(any("spoof" in e for e in errs_spoof))
        self.assertTrue(any("Cloudiny/" in e for e in errs_spoof))

    def test_rejects_non_headless_or_bad_contract_defaults(self) -> None:
        errs = self._run_static([_valid_entry(has_gui=True, default_framegen="fsr3", supports_framegen=False)])
        self.assertTrue(any("has_gui MUST be false" in e for e in errs))
        self.assertTrue(any("default_framegen must be 'off'" in e for e in errs))

    def test_rejects_dmca_and_piracy_text(self) -> None:
        errs_keys = self._run_static([_valid_entry(summary_en="Requires prod.keys and title.keys to unpack your dump.")])
        self.assertTrue(any("prod.keys" in e for e in errs_keys))

        errs_rom = self._run_static([_valid_entry(highlights_en=["Download the ROM from mega.nz first"])])
        self.assertTrue(any("banned anti-DMCA" in e for e in errs_rom))

    def test_live_validator_accepts_clean_repo_and_rejects_dmca_artifacts(self) -> None:
        valid_sha = hashlib.sha256(b"appimage").hexdigest()

        def fake_json_clean(url: str) -> Any:
            if url.endswith("/repos/NikoruDev/mtf-ps5-recomp"):
                return {"private": False, "archived": False, "disabled": False, "default_branch": "main", "license": {"spdx_id": "GPL-3.0"}}
            if "/git/trees/" in url:
                return {"tree": [{"path": "README.md"}, {"path": "builder/cli.py"}, {"path": "port_config.json"}]}
            if url.endswith("/releases/latest"):
                return {
                    "tag_name": "v0.1.0",
                    "draft": False,
                    "body": "Fast Update Only (Send eboot.bin).",
                    "assets": [
                        {"name": "MTF-v0.1.0-linux-x64.AppImage", "browser_download_url": "https://example.invalid/a"},
                        {"name": "MTF-v0.1.0-linux-x64.AppImage.sha256", "browser_download_url": "https://example.invalid/a.sha256"},
                    ],
                }
            raise AssertionError(url)

        self.assertEqual(
            validate_entry_live(_valid_entry(), get_json=fake_json_clean, get_text=lambda _u: f"{valid_sha}  MTF\n"),
            [],
        )

        def fake_json_dirty(url: str) -> Any:
            if url.endswith("/repos/NikoruDev/mtf-ps5-recomp"):
                return {"private": False, "archived": False, "disabled": False, "default_branch": "main", "license": {"spdx_id": "NOASSERTION"}}
            if "/git/trees/" in url:
                return {"tree": [{"path": "romfs/game.nsp"}, {"path": "keys/prod.keys"}, {"path": "eboot.bin"}]}
            if url.endswith("/releases/latest"):
                return {
                    "tag_name": "v0.1.0",
                    "draft": False,
                    "body": "Get roms at nsw2u",
                    "assets": [
                        {"name": "installer.exe", "browser_download_url": "https://example.invalid/x.exe"},
                    ],
                }
            raise AssertionError(url)

        dirty_errs = validate_entry_live(_valid_entry(), get_json=fake_json_dirty, get_text=lambda _u: "not-a-sha")
        self.assertTrue(any("OSI-approved open-source LICENSE" in e for e in dirty_errs))
        self.assertTrue(any("prod.keys" in e for e in dirty_errs))
        self.assertTrue(any("eboot.bin" in e for e in dirty_errs))
        self.assertTrue(any("installer.exe" in e for e in dirty_errs))
        self.assertTrue(any("*-linux-x64.AppImage" in e for e in dirty_errs))
        self.assertTrue(any("banned anti-DMCA" in e for e in dirty_errs))

    def test_accepts_universal_eboot_contract_keys(self) -> None:
        valid_sha = "0123456789abcdef" * 4
        universal_entry = _valid_entry(
            source_platform="SW2",
            eboot_source="universal",
            universal_eboot="ps5recomphub_nxrt",
            universal_eboot_min_version="1.0.0",
        )
        custom_entry = _valid_entry(
            id="mariotennis2",
            title_id="PPSA99502",
            repo="NikoruDev/mtf2-ps5-recomp",
            data_slug="mtf2-ps5",
            source_platform="SW",
            eboot_source="custom",
            universal_eboot="custom",
            universal_eboot_min_version="1.0.0",
            custom_eboot_url="https://github.com/NikoruDev/mtf2-ps5-recomp/releases/download/v1.0.0/universal-eboot.bin",
            custom_eboot_sha256=valid_sha,
        )
        custom_bundled_entry = _valid_entry(
            id="mariotennis3",
            title_id="PPSA99503",
            repo="NikoruDev/mtf3-ps5-recomp",
            data_slug="mtf3-ps5",
            source_platform="SW2",
            eboot_source="custom",
            universal_eboot="custom",
            universal_eboot_min_version="1.0.0",
            custom_eboot_url="",
            custom_eboot_sha256="",
        )
        self.assertEqual(self._run_static([universal_entry, custom_entry, custom_bundled_entry]), [])

    def test_rejects_invalid_universal_eboot_contract_values(self) -> None:
        bad_platform = _valid_entry(source_platform="PS4")
        errs_plat = self._run_static([bad_platform])
        self.assertTrue(any("source_platform must be one of" in e for e in errs_plat), errs_plat)

        bad_source = _valid_entry(eboot_source="local")
        errs_src = self._run_static([bad_source])
        self.assertTrue(any("eboot_source must be one of" in e for e in errs_src), errs_src)

        bad_custom = _valid_entry(
            eboot_source="custom",
            universal_eboot="custom",
            custom_eboot_url="http://insecure.invalid/eboot.bin",
            custom_eboot_sha256="not-a-sha256",
        )
        errs_custom = self._run_static([bad_custom])
        self.assertTrue(any("custom_eboot_url must be an https://" in e for e in errs_custom), errs_custom)
        self.assertTrue(any("custom_eboot_sha256 must be a 64-char" in e for e in errs_custom), errs_custom)


if __name__ == "__main__":
    unittest.main()
