#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Strict schema, contract, universal_eboots registry, security, and anti-DMCA validator."""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any, Callable
from urllib.parse import urlparse

DEFAULT_RUNTIMES_PATH = Path(__file__).resolve().parent.parent / "data" / "universal_eboots.json"

ALLOWED_KEYS = frozenset(
    {
        "id",
        "title_id",
        "name",
        "series",
        "author",
        "author_url",
        "repo",
        "fallback_repo",
        "data_slug",
        "has_gui",
        "default_res",
        "default_render_res",
        "default_upscaler",
        "scaling_mode",
        "romfs_mode",
        "default_fps_cap",
        "default_framegen",
        "default_fps_hud",
        "default_hud_pos",
        "supports_framegen",
        "supports_fps_hud",
        "supports_hud_position",
        "supports_mods",
        "gamebanana_game_id",
        "youtube_video_id",
        "youtube_id",
        "status",
        "resolution",
        "fps",
        "accent",
        "accent2",
        "badges",
        "highlights_en",
        "highlights_es",
        "summary_en",
        "summary_es",
        "source_platform",
        "eboot_source",
        "universal_eboot",
        "universal_eboot_min_version",
        "custom_eboot_url",
        "custom_eboot_sha256",
    }
)

OFFICIAL_EXTRA_KEYS = frozenset({"release_soon", "supports_lsfg", "version"})

COMMON_REQUIRED_KEYS = (
    "id",
    "title_id",
    "name",
    "series",
    "author",
    "repo",
    "has_gui",
    "default_res",
    "default_render_res",
    "default_upscaler",
    "scaling_mode",
    "romfs_mode",
    "default_fps_cap",
    "default_framegen",
    "default_fps_hud",
    "default_hud_pos",
    "supports_framegen",
    "supports_fps_hud",
    "supports_hud_position",
    "status",
    "resolution",
    "fps",
    "accent",
    "accent2",
    "summary_en",
    "highlights_en",
    "source_platform",
    "eboot_source",
    "universal_eboot",
)

COMMUNITY_REQUIRED_KEYS = COMMON_REQUIRED_KEYS + (
    "supports_mods",
    "gamebanana_game_id",
)

ID_RE = re.compile(r"^[a-z0-9][a-z0-9_-]{1,23}$")
TITLE_ID_RE = re.compile(r"^PPSA\d{5}$")
REPO_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.-]{0,38}/[A-Za-z0-9_.-]{1,100}$")
AUTHOR_RE = re.compile(r"^@?[A-Za-z0-9][A-Za-z0-9_.-]{0,38}$")
HEX_COLOR_RE = re.compile(r"^#[0-9a-fA-F]{6}$")
YT_ID_RE = re.compile(r"^[A-Za-z0-9_-]{11}$")
RES_RE = re.compile(r"^(\d{3,4})x(\d{3,4})$")
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+$")

VALID_RES = frozenset({"1280x720", "1920x1080", "2560x1440", "3840x2160"})
VALID_UPSCALERS = frozenset({"native", "none", "fsr", "fsr1", "fsr2", "fsr3", "taau", "nis", "bilinear"})
ACTIVE_UPSCALERS = frozenset({"fsr", "fsr1", "fsr2", "fsr3", "taau"})
PASSIVE_UPSCALERS = frozenset({"native", "none"})
VALID_SCALING_MODES = frozenset(
    {
        "native_4k",
        "native_1440p",
        "native_1080p",
        "native_720p",
        "fsr_1440p_to_4k",
        "fsr_1080p_to_4k",
        "fsr_1080p_to_1440p",
        "taau_1440p_to_4k",
        "taau_1080p_to_4k",
        "custom",
    }
)
SCALING_MODE_RULES: dict[str, tuple[str, str, frozenset[str]]] = {
    "native_4k": ("3840x2160", "3840x2160", PASSIVE_UPSCALERS),
    "native_1440p": ("2560x1440", "2560x1440", PASSIVE_UPSCALERS),
    "native_1080p": ("1920x1080", "1920x1080", PASSIVE_UPSCALERS),
    "native_720p": ("1280x720", "1280x720", PASSIVE_UPSCALERS),
    "fsr_1440p_to_4k": ("3840x2160", "2560x1440", frozenset({"fsr", "fsr1", "fsr2", "fsr3"})),
    "fsr_1080p_to_4k": ("3840x2160", "1920x1080", frozenset({"fsr", "fsr1", "fsr2", "fsr3"})),
    "fsr_1080p_to_1440p": ("2560x1440", "1920x1080", frozenset({"fsr", "fsr1", "fsr2", "fsr3"})),
    "taau_1440p_to_4k": ("3840x2160", "2560x1440", frozenset({"taau"})),
    "taau_1080p_to_4k": ("3840x2160", "1920x1080", frozenset({"taau"})),
}
VALID_ROMFS_MODES = frozenset({"loose", "nup"})
VALID_FPS_CAP = frozenset({30, 60, 120})
VALID_FRAMEGEN = frozenset({"off", "fsr3"})
VALID_HUD_POS = frozenset({"top_right", "top_center", "top_left", "bottom_left", "bottom_right"})
VALID_STATUS = frozenset({"playable", "wip"})
VALID_BADGES = frozenset({"60fps", "framegen", "mods", "ffpkg", "builders", "lsfg", "on-ps5"})
VALID_SOURCE_PLATFORMS = frozenset({"SW", "SW2"})
VALID_EBOOT_SOURCES = frozenset({"universal", "custom"})

# OSI-approved open-source SPDX identifiers accepted for community ports.
ALLOWED_LICENSES = frozenset(
    {
        "GPL-3.0",
        "GPL-3.0-only",
        "GPL-3.0-or-later",
        "GPL-2.0",
        "GPL-2.0-only",
        "GPL-2.0-or-later",
        "LGPL-3.0",
        "LGPL-2.1",
        "MIT",
        "BSD-2-Clause",
        "BSD-3-Clause",
        "Apache-2.0",
        "MPL-2.0",
        "ISC",
        "Zlib",
    }
)

# Forbidden filenames/extensions in repository trees or release assets (anti-DMCA / anti-piracy / malware safety).
FORBIDDEN_FILE_PATTERNS: tuple[tuple[re.Pattern[str], str], ...] = (
    (re.compile(r"(?:^|/)(?:prod|title|console|dev)\.keys$", re.I), "decryption key file"),
    (re.compile(r"\.(?:nsp|xci|nsz|xcz|nca|nup|romfs|ffpkg|spv)$", re.I), "copyrighted game/shader binary extension"),
    (re.compile(r"(?:^|/)(?:romfs\.bin|eboot\.bin|ent_table\.bin|shader-cache\.pack)$", re.I), "pre-built game/shader binary"),
    (re.compile(r"(?:^|/)(?:exefs|romfs)/", re.I), "extracted game dump directory (exefs/ or romfs/)"),
)

FORBIDDEN_RELEASE_ASSET_EXTS = (".exe", ".msi", ".bat", ".cmd", ".ps1", ".dmg", ".pkg", ".nsp", ".xci", ".nsz", ".xcz", ".nup", ".ffpkg", ".keys", ".bin")

# Forbidden terms in JSON metadata, README, or release notes (anti-DMCA / zero piracy / zero key requests).
BANNED_TEXT_PATTERNS: tuple[tuple[re.Pattern[str], str], ...] = (
    (re.compile(r"\bprod\.keys\b", re.I), "references prod.keys (decrypted dumps only)"),
    (re.compile(r"\btitle\.keys\b", re.I), "references title.keys (decrypted dumps only)"),
    (re.compile(r"\b(?:download|get)\s+(?:the\s+)?(?:rom|nsp|xci|nsz|game\s+dump)\b", re.I), "ROM/game download reference"),
    (re.compile(r"\b(?:nsw2u|nxbrew|ziperto|eggns|1fichier|mediafire|mega\.nz|anonfiles|gofile\.io)\b", re.I), "file-sharing / piracy host"),
    (re.compile(r"drive\.google\.com/file/", re.I), "direct Google Drive file link"),
    (re.compile(r"magnet:\?xt=urn:btih:", re.I), "torrent magnet link"),
    (re.compile(r"\.torrent\b", re.I), "torrent file reference"),
    (re.compile(r"git" + r"ea", re.I), "private git host reference"),
    (
        re.compile(
            r"(?:^|[^0-9])(?:10\.0\.0\.\d{1,3}|192\.168\.\d{1,3}\.\d{1,3}|"
            r"172\.(?:1[6-9]|2\d|3[01])\.\d{1,3}\.\d{1,3}|127\.0\.0\.\d{1,3})(?:$|[^0-9])"
        ),
        "private LAN IP address",
    ),
)

HttpJsonFn = Callable[[str], Any]
HttpTextFn = Callable[[str], str]


def load_universal_eboots(path: Path | str | None = None) -> dict[str, dict[str, Any]]:
    """Load ``data/universal_eboots.json`` and return a dict keyed by runtime ID."""
    target = Path(path) if path is not None else DEFAULT_RUNTIMES_PATH
    raw = json.loads(target.read_text(encoding="utf-8"))
    if not isinstance(raw, dict) or not isinstance(raw.get("runtimes"), list) or not raw["runtimes"]:
        raise ValueError(f"Invalid universal_eboots registry: {target}")
    by_id: dict[str, dict[str, Any]] = {}
    for rt in raw["runtimes"]:
        if not isinstance(rt, dict) or not isinstance(rt.get("id"), str) or not rt["id"].strip():
            raise ValueError(f"Invalid runtime entry in {target}")
        by_id[rt["id"].strip()] = rt
    return by_id


def _default_headers() -> dict[str, str]:
    headers = {
        "User-Agent": "Cloudiny-CommunityPorts-Validator/1.0",
        "Accept": "application/vnd.github+json",
    }
    tok = os.environ.get("GITHUB_TOKEN", "").strip()
    if tok:
        headers["Authorization"] = f"Bearer {tok}"
    return headers


def _http_get_json(url: str) -> Any:
    req = urllib.request.Request(url, headers=_default_headers())
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _http_get_text(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "Cloudiny-CommunityPorts-Validator/1.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        return resp.read(256 * 1024).decode("utf-8", errors="ignore")


def _scan_text_for_banned(text: str, label: str, errors: list[str]) -> None:
    if not text:
        return
    for pat, reason in BANNED_TEXT_PATTERNS:
        if pat.search(text):
            errors.append(f"{label}: banned anti-DMCA content detected ({reason})")


def _scan_paths_for_forbidden(paths: list[str], label: str, errors: list[str]) -> None:
    for p in paths:
        norm = str(p).replace("\\", "/").strip()
        for pat, reason in FORBIDDEN_FILE_PATTERNS:
            if pat.search(norm):
                errors.append(f"{label}: forbidden file path {norm!r} ({reason})")


def _is_valid_https_url(url: Any) -> bool:
    if not isinstance(url, str) or not url.strip():
        return False
    u = url.strip()
    if not u.startswith("https://"):
        return False
    parsed = urlparse(u)
    host = (parsed.hostname or "").lower()
    if not host or host == "localhost":
        return False
    return True


def _parse_dims(value: Any, field_name: str, prefix: str, errors: list[str]) -> tuple[int, int] | None:
    if not isinstance(value, str) or not value.strip():
        errors.append(f"{prefix}: {field_name} must be a non-empty 'WxH' string")
        return None
    m = RES_RE.fullmatch(value.strip())
    if not m:
        errors.append(f"{prefix}: invalid {field_name} format {value!r} (expected 'WxH')")
        return None
    w, h = int(m.group(1)), int(m.group(2))
    if not (640 <= w <= 7680 and 360 <= h <= 4320):
        errors.append(f"{prefix}: {field_name} out of bounds ({w}x{h})")
        return None
    return w, h


def _validate_scaling_contract(entry: dict[str, Any], prefix: str, errors: list[str]) -> tuple[str, str]:
    default_res = str(entry["default_res"]).strip()
    if default_res not in VALID_RES:
        errors.append(f"{prefix}: default_res must be one of {sorted(VALID_RES)}")
    out_dims = _parse_dims(entry["default_res"], "default_res", prefix, errors)
    render_dims = _parse_dims(entry["default_render_res"], "default_render_res", prefix, errors)

    raw_up = entry["default_upscaler"]
    default_upscaler = raw_up.strip().lower() if isinstance(raw_up, str) else ""
    if default_upscaler not in VALID_UPSCALERS:
        errors.append(f"{prefix}: default_upscaler must be one of {sorted(VALID_UPSCALERS)}")

    raw_sm = entry["scaling_mode"]
    scaling_mode = raw_sm.strip().lower() if isinstance(raw_sm, str) else ""
    if scaling_mode not in VALID_SCALING_MODES:
        errors.append(f"{prefix}: scaling_mode must be one of {sorted(VALID_SCALING_MODES)}")

    if out_dims and render_dims and default_upscaler in VALID_UPSCALERS:
        out_w, out_h = out_dims
        ren_w, ren_h = render_dims
        out_str = f"{out_w}x{out_h}"
        ren_str = f"{ren_w}x{ren_h}"

        if default_upscaler in ACTIVE_UPSCALERS:
            if ren_str == out_str:
                errors.append(
                    f"{prefix}: default_upscaler={default_upscaler!r} cannot be active when "
                    f"default_render_res ({ren_str}) == default_res ({out_str})"
                )
            elif ren_w > out_w or ren_h > out_h:
                errors.append(
                    f"{prefix}: default_render_res ({ren_str}) cannot exceed default_res ({out_str})"
                )
        elif default_upscaler in PASSIVE_UPSCALERS and ren_str != out_str:
            errors.append(
                f"{prefix}: default_upscaler={default_upscaler!r} requires "
                f"default_render_res ({ren_str}) == default_res ({out_str})"
            )

        if scaling_mode in SCALING_MODE_RULES:
            req_out, req_ren, req_upscalers = SCALING_MODE_RULES[scaling_mode]
            if out_str != req_out:
                errors.append(f"{prefix}: scaling_mode={scaling_mode!r} requires default_res={req_out!r} (got {out_str!r})")
            if ren_str != req_ren:
                errors.append(
                    f"{prefix}: scaling_mode={scaling_mode!r} requires default_render_res={req_ren!r} (got {ren_str!r})"
                )
            if default_upscaler not in req_upscalers:
                errors.append(
                    f"{prefix}: scaling_mode={scaling_mode!r} requires default_upscaler in {sorted(req_upscalers)} "
                    f"(got {default_upscaler!r})"
                )

    return default_upscaler, scaling_mode


def validate_entry_static(
    entry: Any,
    index: int,
    *,
    official_ids: set[str],
    official_tids: set[str],
    official_repos: set[str],
    official_slugs: set[str],
    seen_ids: set[str],
    seen_tids: set[str],
    seen_repos: set[str],
    seen_slugs: set[str],
    runtimes_by_id: dict[str, dict[str, Any]] | None = None,
    is_official: bool = False,
    warnings: list[str] | None = None,
) -> list[str]:
    errors: list[str] = []
    prefix = f"{'official' if is_official else 'entry'}[{index}]"
    if not isinstance(entry, dict):
        return [f"{prefix}: must be a JSON object"]

    allowed_keys = ALLOWED_KEYS | OFFICIAL_EXTRA_KEYS if is_official else ALLOWED_KEYS
    unknown = sorted(set(entry.keys()) - allowed_keys)
    if unknown:
        errors.append(f"{prefix}: unknown/disallowed fields: {', '.join(unknown)}")

    required_keys = COMMON_REQUIRED_KEYS if is_official else COMMUNITY_REQUIRED_KEYS
    missing = [k for k in required_keys if k not in entry]
    if missing:
        errors.append(f"{prefix}: missing required fields: {', '.join(missing)}")
    if errors:
        return errors

    pid = str(entry["id"]).strip()
    tid = str(entry["title_id"]).strip()
    name = str(entry["name"]).strip()
    series = str(entry["series"]).strip()
    raw_author = entry["author"]
    author = raw_author.strip() if isinstance(raw_author, str) else ""
    status = str(entry["status"]).strip()
    raw_repo = entry["repo"]
    repo = raw_repo.strip() if isinstance(raw_repo, str) else ""
    data_slug = str(entry.get("data_slug") or f"{pid}-ps5").strip()

    if not ID_RE.fullmatch(pid):
        errors.append(f"{prefix}: invalid id {pid!r} (expected lowercase [a-z0-9_-], 2-24 chars)")
    if not TITLE_ID_RE.fullmatch(tid):
        errors.append(f"{prefix}: invalid title_id {tid!r} (expected PPSAxxxxx)")
    if not name or len(name) > 90:
        errors.append(f"{prefix}: name must be 1-90 characters")
    if not series or len(series) > 60:
        errors.append(f"{prefix}: series must be 1-60 characters")
    if not author or not AUTHOR_RE.fullmatch(author):
        errors.append(f"{prefix}: invalid or empty author handle {raw_author!r}")
    elif is_official and author != "Cloudiny":
        errors.append(f"{prefix}: official port author must be 'Cloudiny' (got {author!r})")
    elif not is_official and author.lstrip("@").lower() == "cloudiny":
        errors.append(f"{prefix}: community ports cannot spoof author 'Cloudiny'")

    if entry["status"] not in VALID_STATUS:
        errors.append(f"{prefix}: status must be 'playable' or 'wip'")

    allow_null_repo = is_official and status == "wip" and raw_repo is None
    if not allow_null_repo:
        if not repo or not REPO_RE.fullmatch(repo):
            errors.append(f"{prefix}: invalid or empty repo {raw_repo!r} (expected 'owner/repo')")
        elif not is_official and repo.split("/", 1)[0].lower() == "cloudiny":
            errors.append(f"{prefix}: community port repo cannot be under 'Cloudiny/'")

    # Collision checks (official & community + ShadowMount+ unique Title ID safety)
    if not is_official and pid.lower() in official_ids:
        errors.append(f"{prefix}: id {pid!r} collides with an official Cloudiny port")
    if pid.lower() in seen_ids:
        errors.append(f"{prefix}: duplicate id {pid!r}")
    seen_ids.add(pid.lower())

    if not is_official and tid.upper() in official_tids:
        errors.append(f"{prefix}: title_id {tid!r} collides with an official Cloudiny port")
    if tid.upper() in seen_tids:
        errors.append(f"{prefix}: duplicate title_id {tid!r} (ShadowMount+ requires unique Title IDs)")
    seen_tids.add(tid.upper())

    if repo:
        if not is_official and repo.lower() in official_repos:
            errors.append(f"{prefix}: repo {repo!r} collides with an official Cloudiny port")
        if repo.lower() in seen_repos:
            errors.append(f"{prefix}: duplicate repo {repo!r}")
        seen_repos.add(repo.lower())

    if not is_official and data_slug.lower() in official_slugs:
        errors.append(f"{prefix}: data_slug {data_slug!r} collides with an existing port")
    if data_slug.lower() in seen_slugs:
        errors.append(f"{prefix}: duplicate data_slug {data_slug!r}")
    seen_slugs.add(data_slug.lower())

    # Optional & media proof fields
    author_url = str(entry.get("author_url") or "").strip()
    if author_url and not (
        author_url.startswith("https://github.com/")
        or author_url.startswith("https://codeberg.org/")
    ):
        errors.append(f"{prefix}: author_url must be an https://github.com/ or https://codeberg.org/ profile URL")

    fallback_repo = str(entry.get("fallback_repo") or "").strip()
    if fallback_repo and not REPO_RE.fullmatch(fallback_repo):
        errors.append(f"{prefix}: fallback_repo must be 'owner/repo' (Codeberg)")

    yt = ""
    had_yt_error = False
    for yt_key in ("youtube_video_id", "youtube_id"):
        if yt_key not in entry:
            continue
        raw_yt = entry[yt_key]
        if raw_yt is None or raw_yt is False:
            continue
        if not isinstance(raw_yt, str):
            errors.append(f"{prefix}: {yt_key} must be an 11-char string, false, or null")
            had_yt_error = True
            continue
        val = raw_yt.strip()
        if not val:
            continue
        if not YT_ID_RE.fullmatch(val):
            errors.append(f"{prefix}: invalid {yt_key} {val!r} (must be exactly 11 chars [A-Za-z0-9_-])")
            had_yt_error = True
            continue
        if not yt and not (yt_key == "youtube_id" and entry.get("youtube_video_id") is False):
            yt = val

    if status == "playable" and not yt and not had_yt_error:
        if is_official:
            if warnings is not None:
                warnings.append(f"{prefix} ({pid}): playable official port omits 'youtube_video_id'")
        else:
            errors.append(
                f"{prefix}: playable community port requires valid 11-char 'youtube_video_id' (or legacy 'youtube_id')"
            )

    # Universal eboot & platform contract
    if entry["source_platform"] not in VALID_SOURCE_PLATFORMS:
        errors.append(f"{prefix}: source_platform must be one of {sorted(VALID_SOURCE_PLATFORMS)}")
    if entry["eboot_source"] not in VALID_EBOOT_SOURCES:
        errors.append(f"{prefix}: eboot_source must be one of {sorted(VALID_EBOOT_SOURCES)}")

    ue = entry["universal_eboot"]
    ue_str = ue.strip() if isinstance(ue, str) else ""
    if not ue_str:
        errors.append(f"{prefix}: universal_eboot must be a non-empty string")

    if "universal_eboot_min_version" in entry:
        uev = entry["universal_eboot_min_version"]
        if not isinstance(uev, str) or not SEMVER_RE.fullmatch(uev.strip()):
            errors.append(f"{prefix}: universal_eboot_min_version must be a valid X.Y.Z semver string")

    raw_romfs_mode = entry["romfs_mode"]
    romfs_mode = raw_romfs_mode.strip().lower() if isinstance(raw_romfs_mode, str) else ""
    if romfs_mode not in VALID_ROMFS_MODES:
        errors.append(f"{prefix}: romfs_mode must be one of {sorted(VALID_ROMFS_MODES)}")

    # Mandatory headless & scaling contract defaults
    if entry["has_gui"] is not False:
        errors.append(f"{prefix}: has_gui MUST be false (headless PS5RecompHub engine required)")
    default_upscaler, _ = _validate_scaling_contract(entry, prefix, errors)

    if isinstance(entry["default_fps_cap"], bool) or entry["default_fps_cap"] not in VALID_FPS_CAP:
        errors.append(f"{prefix}: default_fps_cap must be one of {sorted(VALID_FPS_CAP)}")
    if entry["default_framegen"] not in VALID_FRAMEGEN:
        errors.append(f"{prefix}: default_framegen must be 'off' or 'fsr3'")
    if not isinstance(entry["default_fps_hud"], bool):
        errors.append(f"{prefix}: default_fps_hud must be boolean")
    if entry["default_hud_pos"] not in VALID_HUD_POS:
        errors.append(f"{prefix}: default_hud_pos must be one of {sorted(VALID_HUD_POS)}")
    for bkey in ("supports_framegen", "supports_fps_hud", "supports_hud_position"):
        if not isinstance(entry[bkey], bool):
            errors.append(f"{prefix}: {bkey} must be boolean")
    if "supports_mods" in entry and not isinstance(entry["supports_mods"], bool):
        errors.append(f"{prefix}: supports_mods must be boolean")
    if "supports_lsfg" in entry and not isinstance(entry["supports_lsfg"], bool):
        errors.append(f"{prefix}: supports_lsfg must be boolean")
    if "version" in entry and (not isinstance(entry["version"], str) or not entry["version"].strip()):
        errors.append(f"{prefix}: version must be a non-empty string")
    if entry["supports_framegen"] is False and entry["default_framegen"] != "off":
        errors.append(f"{prefix}: default_framegen must be 'off' when supports_framegen is false")
    if "gamebanana_game_id" in entry and (
        isinstance(entry["gamebanana_game_id"], bool)
        or not isinstance(entry["gamebanana_game_id"], int)
        or entry["gamebanana_game_id"] < 0
    ):
        errors.append(f"{prefix}: gamebanana_game_id must be a non-negative integer")

    # Cross-check against universal_eboots.json or custom eboot requirements
    eboot_source = entry["eboot_source"]
    if eboot_source == "universal":
        if runtimes_by_id is not None:
            if ue_str not in runtimes_by_id:
                if not (is_official and ue_str == f"ps5recomphub_{pid}"):
                    errors.append(
                        f"{prefix}: unknown universal_eboot {ue_str!r} (expected one of {sorted(runtimes_by_id.keys())})"
                    )
            else:
                rt = runtimes_by_id[ue_str]
                supported_up = {str(u).lower() for u in rt.get("upscalers_supported", [])}
                if default_upscaler in VALID_UPSCALERS and default_upscaler not in supported_up:
                    errors.append(
                        f"{prefix}: runtime {ue_str!r} does not support upscaler {default_upscaler!r} "
                        f"(supported: {sorted(supported_up)})"
                    )
                if entry["default_framegen"] != "off" and not bool(rt.get("framegen_supported", False)):
                    errors.append(
                        f"{prefix}: runtime {ue_str!r} has framegen_supported=false; "
                        "cannot enable default_framegen (use 'ps5recomphub_orbitals' or eboot_source='custom')"
                    )
                supported_romfs = {str(m).lower() for m in rt.get("romfs_modes_supported", [])}
                if romfs_mode in VALID_ROMFS_MODES and romfs_mode not in supported_romfs:
                    errors.append(
                        f"{prefix}: runtime {ue_str!r} does not support romfs_mode={romfs_mode!r} "
                        f"(supported: {sorted(supported_romfs)})"
                    )
    elif eboot_source == "custom":
        if ue_str and ue_str != "custom":
            errors.append(f"{prefix}: eboot_source='custom' requires universal_eboot='custom' (got {ue_str!r})")
        ceu = entry.get("custom_eboot_url")
        ces = entry.get("custom_eboot_sha256")
        if not _is_valid_https_url(ceu):
            errors.append(f"{prefix}: custom_eboot_url must be a valid https:// URL when eboot_source='custom'")
        else:
            _scan_text_for_banned(str(ceu).strip(), f"{prefix} ({pid})", errors)
        if not isinstance(ces, str) or not SHA256_RE.fullmatch(ces.strip()):
            errors.append(
                f"{prefix}: custom_eboot_sha256 must be a 64-char lowercase hex SHA-256 digest when eboot_source='custom'"
            )

    if not HEX_COLOR_RE.fullmatch(str(entry["accent"])):
        errors.append(f"{prefix}: accent must be #RRGGBB")
    if not HEX_COLOR_RE.fullmatch(str(entry["accent2"])):
        errors.append(f"{prefix}: accent2 must be #RRGGBB")

    badges = entry.get("badges", [])
    if not isinstance(badges, list) or any(str(b) not in VALID_BADGES for b in badges):
        errors.append(f"{prefix}: badges must be a subset of {sorted(VALID_BADGES)}")

    summary_en = str(entry["summary_en"]).strip()
    summary_es = str(entry.get("summary_es") or "").strip()
    if len(summary_en) < 20 or len(summary_en) > 450:
        errors.append(f"{prefix}: summary_en must be 20-450 characters")
    if summary_es and len(summary_es) > 450:
        errors.append(f"{prefix}: summary_es must be <= 450 characters")

    hl_en = entry["highlights_en"]
    if not isinstance(hl_en, list) or not (1 <= len(hl_en) <= 8) or any(not str(x).strip() for x in hl_en):
        errors.append(f"{prefix}: highlights_en must be a list of 1-8 non-empty strings")
    hl_es = entry.get("highlights_es", [])
    if hl_es and (not isinstance(hl_es, list) or len(hl_es) > 8):
        errors.append(f"{prefix}: highlights_es must be a list of <= 8 strings")

    # Anti-DMCA & clean-room text scan across all text fields
    combined_text = "\n".join(
        [
            name,
            series,
            summary_en,
            summary_es,
            *(str(x) for x in (hl_en if isinstance(hl_en, list) else [])),
            *(str(x) for x in (hl_es if isinstance(hl_es, list) else [])),
        ]
    )
    _scan_text_for_banned(combined_text, f"{prefix} ({pid})", errors)
    return errors


def validate_entry_live(
    entry: dict[str, Any],
    *,
    get_json: HttpJsonFn = _http_get_json,
    get_text: HttpTextFn = _http_get_text,
) -> list[str]:
    """Audit live GitHub repository metadata, OSI license, file tree, and latest release assets."""
    errors: list[str] = []
    repo = str(entry["repo"]).strip()
    label = f"live({repo})"

    # 1. Repository metadata + OSI open-source license
    try:
        repo_meta = get_json(f"https://api.github.com/repos/{repo}")
    except Exception as exc:
        return [f"{label}: failed to fetch GitHub repo metadata: {exc}"]

    if not isinstance(repo_meta, dict):
        return [f"{label}: invalid repo metadata payload"]
    if repo_meta.get("private") is True:
        errors.append(f"{label}: repository must be public")
    if repo_meta.get("archived") is True:
        errors.append(f"{label}: repository is archived")
    if repo_meta.get("disabled") is True:
        errors.append(f"{label}: repository is disabled")

    lic = repo_meta.get("license") if isinstance(repo_meta.get("license"), dict) else {}
    spdx = str(lic.get("spdx_id") or "").strip()
    if spdx not in ALLOWED_LICENSES:
        errors.append(
            f"{label}: repository MUST have an OSI-approved open-source LICENSE (found {spdx!r}; allowed: {', '.join(sorted(ALLOWED_LICENSES))})"
        )

    default_branch = str(repo_meta.get("default_branch") or "main").strip()

    # 2. Repository file tree scan for forbidden DMCA/piracy/key/binary artifacts
    try:
        tree_data = get_json(f"https://api.github.com/repos/{repo}/git/trees/{default_branch}?recursive=1")
        if isinstance(tree_data, dict) and isinstance(tree_data.get("tree"), list):
            paths = [str(item.get("path", "")) for item in tree_data["tree"] if isinstance(item, dict)]
            _scan_paths_for_forbidden(paths, f"{label} repo tree", errors)
    except Exception as exc:
        errors.append(f"{label}: could not audit repository file tree: {exc}")

    # 3. Latest release audit: must contain *-linux-x64.AppImage + valid .sha256, zero forbidden assets
    try:
        rel = get_json(f"https://api.github.com/repos/{repo}/releases/latest")
    except Exception as exc:
        errors.append(f"{label}: no published /releases/latest found: {exc}")
        return errors

    if not isinstance(rel, dict) or not str(rel.get("tag_name") or "").strip():
        errors.append(f"{label}: invalid latest release payload")
        return errors
    if rel.get("draft") is True:
        errors.append(f"{label}: latest release cannot be a draft")

    _scan_text_for_banned(str(rel.get("body") or ""), f"{label} release notes", errors)

    assets = rel.get("assets") if isinstance(rel.get("assets"), list) else []
    by_name: dict[str, dict[str, Any]] = {}
    for a in assets:
        if not isinstance(a, dict):
            continue
        aname = str(a.get("name") or "").strip()
        if not aname:
            continue
        by_name[aname] = a
        low = aname.lower()
        if any(low.endswith(ext) for ext in FORBIDDEN_RELEASE_ASSET_EXTS):
            errors.append(f"{label}: forbidden release asset {aname!r} (only Linux .AppImage + .sha256 allowed)")
        _scan_paths_for_forbidden([aname], f"{label} release asset", errors)

    appimages = [n for n in by_name if n.endswith("-linux-x64.AppImage")]
    if not appimages:
        errors.append(f"{label}: latest release missing required '*-linux-x64.AppImage' asset")
    else:
        app_name = appimages[0]
        sha_name = f"{app_name}.sha256"
        sha_asset = by_name.get(sha_name)
        if not sha_asset or not sha_asset.get("browser_download_url"):
            errors.append(f"{label}: latest release missing matching '{sha_name}' checksum sidecar")
        else:
            try:
                sha_text = get_text(str(sha_asset["browser_download_url"])).strip()
                tok = sha_text.split()[0].lower() if sha_text else ""
                if not SHA256_RE.fullmatch(tok):
                    errors.append(f"{label}: '{sha_name}' does not contain a valid 64-char SHA-256 hex digest")
            except Exception as exc:
                errors.append(f"{label}: failed to download '{sha_name}': {exc}")

    # 4. If an optional Codeberg fallback_repo is declared, run the exact same anti-DMCA & release audit on Codeberg!
    fb_repo = str(entry.get("fallback_repo") or "").strip()
    if fb_repo:
        fb_label = f"live-codeberg({fb_repo})"
        try:
            cb_meta = get_json(f"https://codeberg.org/api/v1/repos/{fb_repo}")
            if isinstance(cb_meta, dict):
                if cb_meta.get("private") is True:
                    errors.append(f"{fb_label}: Codeberg mirror repository must be public")
                cb_branch = str(cb_meta.get("default_branch") or "main").strip()
                try:
                    cb_tree = get_json(
                        f"https://codeberg.org/api/v1/repos/{fb_repo}/git/trees/{cb_branch}?recursive=1"
                    )
                    if isinstance(cb_tree, dict) and isinstance(cb_tree.get("tree"), list):
                        cb_paths = [str(it.get("path", "")) for it in cb_tree["tree"] if isinstance(it, dict)]
                        _scan_paths_for_forbidden(cb_paths, f"{fb_label} repo tree", errors)
                except Exception as exc:
                    errors.append(f"{fb_label}: could not audit Codeberg file tree: {exc}")
            cb_rel = get_json(f"https://codeberg.org/api/v1/repos/{fb_repo}/releases/latest")
            if isinstance(cb_rel, dict):
                _scan_text_for_banned(str(cb_rel.get("body") or ""), f"{fb_label} release notes", errors)
                cb_assets = cb_rel.get("assets") if isinstance(cb_rel.get("assets"), list) else []
                cb_by_name: dict[str, dict[str, Any]] = {}
                for a in cb_assets:
                    if not isinstance(a, dict):
                        continue
                    aname = str(a.get("name") or "").strip()
                    if not aname:
                        continue
                    cb_by_name[aname] = a
                    if any(aname.lower().endswith(ext) for ext in FORBIDDEN_RELEASE_ASSET_EXTS):
                        errors.append(f"{fb_label}: forbidden Codeberg release asset {aname!r}")
                    _scan_paths_for_forbidden([aname], f"{fb_label} release asset", errors)
                cb_apps = [n for n in cb_by_name if n.endswith("-linux-x64.AppImage")]
                if not cb_apps or f"{cb_apps[0]}.sha256" not in cb_by_name:
                    errors.append(f"{fb_label}: Codeberg latest release missing *-linux-x64.AppImage or matching .sha256")
        except Exception as exc:
            errors.append(f"{fb_label}: failed to audit Codeberg fallback_repo: {exc}")

    return errors


def _resolve_runtimes_path(official_path: Path, runtimes_path: Path | None) -> Path:
    if runtimes_path is not None:
        return runtimes_path
    sibling = official_path.parent / "universal_eboots.json"
    if sibling.is_file():
        return sibling
    return DEFAULT_RUNTIMES_PATH


def validate_catalog_files(
    official_path: Path,
    community_path: Path,
    *,
    runtimes_path: Path | None = None,
    live: bool = False,
    get_json: HttpJsonFn = _http_get_json,
    get_text: HttpTextFn = _http_get_text,
    warnings: list[str] | None = None,
) -> list[str]:
    errors: list[str] = []
    try:
        runtimes_by_id = load_universal_eboots(_resolve_runtimes_path(official_path, runtimes_path))
    except Exception as exc:
        return [f"Failed to load universal_eboots.json: {exc}"]

    try:
        official_raw = json.loads(official_path.read_text(encoding="utf-8"))
    except Exception as exc:
        return [f"{official_path}: invalid JSON: {exc}"]
    if not isinstance(official_raw, list):
        return [f"{official_path}: must be a JSON array"]

    official_ids: set[str] = set()
    official_tids: set[str] = set()
    official_repos: set[str] = set()
    official_slugs: set[str] = set()

    for idx, item in enumerate(official_raw):
        errors.extend(
            validate_entry_static(
                item,
                idx,
                official_ids=official_ids,
                official_tids=official_tids,
                official_repos=official_repos,
                official_slugs=official_slugs,
                seen_ids=official_ids,
                seen_tids=official_tids,
                seen_repos=official_repos,
                seen_slugs=official_slugs,
                runtimes_by_id=runtimes_by_id,
                is_official=True,
                warnings=warnings,
            )
        )

    try:
        community_raw = json.loads(community_path.read_text(encoding="utf-8"))
    except Exception as exc:
        return [f"{community_path}: invalid JSON: {exc}"]

    if not isinstance(community_raw, list):
        return [f"{community_path}: must be a JSON array"]

    seen_ids: set[str] = set()
    seen_tids: set[str] = set()
    seen_repos: set[str] = set()
    seen_slugs: set[str] = set()

    for idx, item in enumerate(community_raw):
        static_errs = validate_entry_static(
            item,
            idx,
            official_ids=official_ids,
            official_tids=official_tids,
            official_repos=official_repos,
            official_slugs=official_slugs,
            seen_ids=seen_ids,
            seen_tids=seen_tids,
            seen_repos=seen_repos,
            seen_slugs=seen_slugs,
            runtimes_by_id=runtimes_by_id,
            is_official=False,
            warnings=warnings,
        )
        errors.extend(static_errs)
        if live and not static_errs and isinstance(item, dict):
            errors.extend(validate_entry_live(item, get_json=get_json, get_text=get_text))

    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate Cloudiny ports.json and community_ports.json")
    parser.add_argument("--official", type=Path, default=Path("data/ports.json"))
    parser.add_argument("--community", type=Path, default=Path("data/community_ports.json"))
    parser.add_argument("--runtimes", type=Path, default=Path("data/universal_eboots.json"))
    parser.add_argument("--live", action="store_true", help="Also audit GitHub repo license, file tree, and latest release")
    args = parser.parse_args(argv)

    warnings: list[str] = []
    errors = validate_catalog_files(
        args.official,
        args.community,
        runtimes_path=args.runtimes,
        live=args.live,
        warnings=warnings,
    )
    for w in warnings:
        print(f"WARN: {w}", file=sys.stderr)
    if errors:
        print("PORT CONTRACT VALIDATION FAILED:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1
    print(
        f"OK: {args.official} + {args.community} passed all "
        f"{'static + live anti-DMCA' if args.live else 'static'} checks against {args.runtimes} "
        f"({len(warnings)} warning(s))."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
