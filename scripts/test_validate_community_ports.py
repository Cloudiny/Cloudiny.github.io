#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Unit tests for strict port contract, universal_eboots registry, anti-DMCA, and live release validator."""

from __future__ import annotations

import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from typing import Any

from validate_community_ports import (
    load_universal_eboots,
    validate_catalog_files,
    validate_entry_live,
)

REPO_ROOT = Path(__file__).resolve().parent.parent
REAL_OFFICIAL_PATH = REPO_ROOT / "data" / "ports.json"
REAL_COMMUNITY_PATH = REPO_ROOT / "data" / "community_ports.json"
REAL_RUNTIMES_PATH = REPO_ROOT / "data" / "universal_eboots.json"


def _valid_official_entry(**overrides: Any) -> dict[str, Any]:
    base: dict[str, Any] = {
        "id": "dkb",
        "title_id": "PPSA99200",
        "name": "Donkey Kong Bananza",
        "series": "3D Platformer",
        "author": "Cloudiny",
        "repo": "Cloudiny/dkb-ps5-recomp",
        "data_slug": "dkb-ps5",
        "has_gui": False,
        "default_res": "2560x1440",
        "default_render_res": "2560x1440",
        "default_upscaler": "native",
        "scaling_mode": "native_1440p",
        "romfs_mode": "loose",
        "default_fps_cap": 60,
        "default_framegen": "off",
        "default_fps_hud": True,
        "default_hud_pos": "top_center",
        "supports_framegen": True,
        "supports_fps_hud": True,
        "supports_hud_position": True,
        "supports_mods": False,
        "gamebanana_game_id": 0,
        "youtube_id": "MXZA_J6WX7M",
        "status": "playable",
        "resolution": "1440p / 4K FSR3",
        "fps": "60 FPS Native",
        "accent": "#eab308",
        "accent2": "#22c55e",
        "badges": ["60fps", "framegen", "ffpkg", "builders"],
        "highlights_en": ["PS5 Fat/Slim verified at 1440p 60 FPS"],
        "summary_en": "Flagship PS5 static recompilation verified on real hardware at 1440p 60 FPS.",
        "source_platform": "SW2",
        "eboot_source": "universal",
        "universal_eboot": "ps5recomphub_las",
        "universal_eboot_min_version": "1.0.0",
    }
    base.update(overrides)
    return base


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
        "default_render_res": "2560x1440",
        "default_upscaler": "native",
        "scaling_mode": "native_1440p",
        "romfs_mode": "loose",
        "default_fps_cap": 60,
        "default_framegen": "off",
        "default_fps_hud": True,
        "default_hud_pos": "top_right",
        "supports_framegen": False,
        "supports_fps_hud": True,
        "supports_hud_position": True,
        "supports_mods": False,
        "gamebanana_game_id": 0,
        "youtube_id": "dQw4w9WgXcQ",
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
        "source_platform": "SW2",
        "eboot_source": "universal",
        "universal_eboot": "ps5recomphub_nxrt",
        "universal_eboot_min_version": "1.0.0",
    }
    base.update(overrides)
    return base


class ValidateCommunityPortsTests(unittest.TestCase):
    def _run_static(
        self,
        community_entries: list[Any],
        official_entries: list[Any] | None = None,
    ) -> list[str]:
        official = official_entries if official_entries is not None else [_valid_official_entry()]
        with tempfile.TemporaryDirectory() as td:
            off_p = Path(td) / "ports.json"
            com_p = Path(td) / "community_ports.json"
            off_p.write_text(json.dumps(official), encoding="utf-8")
            com_p.write_text(json.dumps(community_entries), encoding="utf-8")
            return validate_catalog_files(
                off_p,
                com_p,
                runtimes_path=REAL_RUNTIMES_PATH,
                live=False,
            )

    def test_universal_eboots_registry_has_all_7_runtimes(self) -> None:
        runtimes = load_universal_eboots(REAL_RUNTIMES_PATH)
        expected = {
            "ps5recomphub_nxrt",
            "ps5recomphub_las",
            "ps5recomphub_las_hwai",
            "ps5recomphub_eow",
            "ps5recomphub_orbitals",
            "ps5recomphub_bayo2",
            "ps5recomphub_bayo3",
        }
        self.assertEqual(set(runtimes.keys()), expected)
        required_rt_keys = {
            "asset_filename",
            "version",
            "size_mib",
            "abi",
            "language",
            "graphics_backend",
            "upscalers_supported",
            "framegen_supported",
            "video_codecs",
            "audio_codecs",
            "romfs_modes_supported",
            "ini_pattern",
            "special_services",
            "memory_profile",
            "use_when_en",
            "use_when_es",
            "limitations_en",
            "limitations_es",
        }
        for rt_id, rt in runtimes.items():
            missing = required_rt_keys - set(rt.keys())
            self.assertEqual(missing, set(), f"{rt_id} missing keys: {missing}")

    def test_real_catalog_passes_strict_validation(self) -> None:
        errs = validate_catalog_files(
            REAL_OFFICIAL_PATH,
            REAL_COMMUNITY_PATH,
            runtimes_path=REAL_RUNTIMES_PATH,
            live=False,
        )
        self.assertEqual(errs, [], f"Real catalog failed validation: {errs}")

    def test_empty_and_valid_entry_pass(self) -> None:
        self.assertEqual(self._run_static([]), [])
        self.assertEqual(self._run_static([_valid_entry()]), [])

    def test_rejects_official_collision_and_cloudiny_spoof(self) -> None:
        errs_id = self._run_static([_valid_entry(id="dkb")])
        self.assertTrue(any("collides" in e for e in errs_id), errs_id)

        errs_tid = self._run_static([_valid_entry(title_id="PPSA99200")])
        self.assertTrue(any("title_id" in e and "collides" in e for e in errs_tid), errs_tid)

        errs_spoof = self._run_static([_valid_entry(author="Cloudiny", repo="Cloudiny/mtf-ps5-recomp")])
        self.assertTrue(any("spoof" in e for e in errs_spoof), errs_spoof)
        self.assertTrue(any("Cloudiny/" in e for e in errs_spoof), errs_spoof)

    def test_rejects_duplicate_title_id_in_official_catalog(self) -> None:
        dup_official = [
            _valid_official_entry(id="port1", title_id="PPSA99200", repo="Cloudiny/p1", data_slug="p1-ps5"),
            _valid_official_entry(id="port2", title_id="PPSA99200", repo="Cloudiny/p2", data_slug="p2-ps5"),
        ]
        errs = self._run_static([], official_entries=dup_official)
        self.assertTrue(any("title_id" in e and "PPSA99200" in e for e in errs), errs)

    def test_rejects_missing_required_contract_fields(self) -> None:
        for missing_key in (
            "author",
            "repo",
            "source_platform",
            "eboot_source",
            "universal_eboot",
            "default_res",
            "default_render_res",
            "default_upscaler",
            "scaling_mode",
            "romfs_mode",
        ):
            bad = _valid_entry()
            bad.pop(missing_key)
            errs = self._run_static([bad])
            self.assertTrue(
                any(missing_key in e for e in errs),
                f"Expected error mentioning {missing_key}, got {errs}",
            )

        errs_empty_author = self._run_static([_valid_entry(author="   ")])
        self.assertTrue(any("author" in e for e in errs_empty_author), errs_empty_author)

    def test_youtube_id_required_for_playable_community_and_strict_11_char_format(self) -> None:
        no_yt_playable = _valid_entry()
        no_yt_playable.pop("youtube_id")
        errs_missing = self._run_static([no_yt_playable])
        self.assertTrue(any("youtube_id" in e for e in errs_missing), errs_missing)

        # WIP community port without youtube_id is allowed
        wip_no_yt = _valid_entry(status="wip")
        wip_no_yt.pop("youtube_id")
        self.assertEqual(self._run_static([wip_no_yt]), [])

        # Invalid youtube_id format (not 11 chars) rejected on any port
        bad_yt_short = _valid_entry(youtube_id="short1")
        errs_short = self._run_static([bad_yt_short])
        self.assertTrue(any("youtube_id" in e for e in errs_short), errs_short)

        bad_yt_wip = _valid_entry(status="wip", youtube_id="not!valid!id")
        errs_bad_wip = self._run_static([bad_yt_wip])
        self.assertTrue(any("youtube_id" in e for e in errs_bad_wip), errs_bad_wip)

    def test_youtube_video_id_primary_and_omit_values_with_legacy_alias(self) -> None:
        # Primary youtube_video_id accepted on playable community port without youtube_id
        primary_playable = _valid_entry(youtube_video_id="dQw4w9WgXcQ")
        primary_playable.pop("youtube_id")
        self.assertEqual(self._run_static([primary_playable]), [])

        # WIP community port can omit video using false, null, or ""
        for omit_val in (False, None, ""):
            wip_omit = _valid_entry(status="wip", youtube_video_id=omit_val)
            wip_omit.pop("youtube_id")
            self.assertEqual(self._run_static([wip_omit]), [], f"Expected {omit_val!r} to be allowed on WIP")

            wip_legacy_omit = _valid_entry(status="wip", youtube_id=omit_val)
            self.assertEqual(self._run_static([wip_legacy_omit]), [], f"Expected legacy {omit_val!r} to be allowed on WIP")

        # Playable community port still requires a valid 11-char ID even when false/null/"" is passed
        for omit_val in (False, None, ""):
            playable_omit = _valid_entry(youtube_video_id=omit_val)
            playable_omit.pop("youtube_id")
            errs = self._run_static([playable_omit])
            self.assertTrue(any("youtube_video_id" in e for e in errs), f"Expected playable rejection for {omit_val!r}, got {errs}")

        # Boolean true, numbers, or invalid 11-char format rejected on youtube_video_id
        for bad_val in (True, 12345, "short1", "not!valid!id"):
            bad_wip = _valid_entry(status="wip", youtube_video_id=bad_val)
            bad_wip.pop("youtube_id")
            errs = self._run_static([bad_wip])
            self.assertTrue(any("youtube_video_id" in e for e in errs), f"Expected rejection for {bad_val!r}, got {errs}")

    def test_rejects_scaling_inconsistencies(self) -> None:
        # native_4k with 1440p render
        e1 = self._run_static([
            _valid_entry(
                default_res="3840x2160",
                default_render_res="2560x1440",
                default_upscaler="native",
                scaling_mode="native_4k",
            )
        ])
        self.assertTrue(e1, "Expected native_4k with non-4K render to fail")

        # native_4k with fsr1 upscaler
        e2 = self._run_static([
            _valid_entry(
                default_res="3840x2160",
                default_render_res="3840x2160",
                default_upscaler="fsr1",
                scaling_mode="native_4k",
            )
        ])
        self.assertTrue(e2, "Expected native_4k with non-native upscaler to fail")

        # fsr_1440p_to_4k with wrong render res or output res or non-FSR upscaler
        e3 = self._run_static([
            _valid_entry(
                default_res="3840x2160",
                default_render_res="1920x1080",
                default_upscaler="fsr1",
                scaling_mode="fsr_1440p_to_4k",
            )
        ])
        self.assertTrue(e3, "Expected fsr_1440p_to_4k with 1080p render to fail")

        e4 = self._run_static([
            _valid_entry(
                default_res="2560x1440",
                default_render_res="2560x1440",
                default_upscaler="fsr1",
                scaling_mode="fsr_1440p_to_4k",
            )
        ])
        self.assertTrue(e4, "Expected fsr_1440p_to_4k with 1440p output to fail")

        e5 = self._run_static([
            _valid_entry(
                default_res="3840x2160",
                default_render_res="2560x1440",
                default_upscaler="taau",
                scaling_mode="fsr_1440p_to_4k",
            )
        ])
        self.assertTrue(e5, "Expected fsr_1440p_to_4k with taau upscaler to fail")

        # upscaler enabled when default_render_res == default_res (even with custom scaling_mode)
        e6 = self._run_static([
            _valid_entry(
                default_res="2560x1440",
                default_render_res="2560x1440",
                default_upscaler="fsr1",
                scaling_mode="custom",
            )
        ])
        self.assertTrue(e6, "Expected active upscaler with render_res == default_res to fail")

        e7 = self._run_static([
            _valid_entry(
                default_res="3840x2160",
                default_render_res="3840x2160",
                default_upscaler="taau",
                scaling_mode="custom",
            )
        ])
        self.assertTrue(e7, "Expected taau with render_res == default_res to fail")

        # Valid upscaled config passes
        valid_taau = _valid_entry(
            default_res="3840x2160",
            default_render_res="2560x1440",
            default_upscaler="taau",
            scaling_mode="taau_1440p_to_4k",
            universal_eboot="ps5recomphub_nxrt",
        )
        self.assertEqual(self._run_static([valid_taau]), [])

    def test_cross_checks_against_universal_eboots_registry(self) -> None:
        # Unknown runtime ID
        errs_unknown = self._run_static([_valid_entry(universal_eboot="ps5recomphub_missing")])
        self.assertTrue(any("universal_eboot" in e for e in errs_unknown), errs_unknown)

        # FrameGen enabled on runtime with framegen_supported: false
        errs_fg = self._run_static([
            _valid_entry(
                universal_eboot="ps5recomphub_nxrt",
                supports_framegen=True,
                default_framegen="fsr3",
            )
        ])
        self.assertTrue(any("FrameGen" in e or "framegen" in e.lower() for e in errs_fg), errs_fg)

        # FrameGen enabled on ps5recomphub_orbitals passes
        ok_fg = _valid_entry(
            universal_eboot="ps5recomphub_orbitals",
            supports_framegen=True,
            default_framegen="fsr3",
        )
        self.assertEqual(self._run_static([ok_fg]), [])

        # Upscaler not in upscalers_supported (taau on ps5recomphub_las)
        errs_up = self._run_static([
            _valid_entry(
                universal_eboot="ps5recomphub_las",
                default_res="3840x2160",
                default_render_res="2560x1440",
                default_upscaler="taau",
                scaling_mode="taau_1440p_to_4k",
            )
        ])
        self.assertTrue(any("upscaler" in e.lower() for e in errs_up), errs_up)

        # romfs_mode="nup" on loose-only runtime (ps5recomphub_las)
        errs_nup = self._run_static([
            _valid_entry(
                universal_eboot="ps5recomphub_las",
                romfs_mode="nup",
            )
        ])
        self.assertTrue(any("romfs_mode" in e for e in errs_nup), errs_nup)

        # romfs_mode="nup" on ps5recomphub_nxrt passes
        self.assertEqual(
            self._run_static([_valid_entry(universal_eboot="ps5recomphub_nxrt", romfs_mode="nup")]),
            [],
        )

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

    def test_accepts_universal_and_custom_eboot_with_https_and_sha256(self) -> None:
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
        self.assertEqual(self._run_static([universal_entry, custom_entry]), [])

    def test_rejects_invalid_universal_or_custom_eboot_contract_values(self) -> None:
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
        self.assertTrue(any("custom_eboot_url" in e and "https://" in e for e in errs_custom), errs_custom)
        self.assertTrue(any("custom_eboot_sha256" in e and "64-char" in e for e in errs_custom), errs_custom)

        # Empty custom_eboot_url and custom_eboot_sha256 on eboot_source="custom" must be rejected
        empty_custom = _valid_entry(
            eboot_source="custom",
            universal_eboot="custom",
            custom_eboot_url="",
            custom_eboot_sha256="",
        )
        errs_empty_custom = self._run_static([empty_custom])
        self.assertTrue(any("custom_eboot_url" in e for e in errs_empty_custom), errs_empty_custom)
        self.assertTrue(any("custom_eboot_sha256" in e for e in errs_empty_custom), errs_empty_custom)


if __name__ == "__main__":
    unittest.main()
