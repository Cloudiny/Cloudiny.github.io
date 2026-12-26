const I18N = {
  en: {
    nav_hub: "Desktop Hub",
    nav_ports: "Ports",
    nav_how: "How It Works",
    hub_eyebrow: "UNIVERSAL DESKTOP LAUNCHER · WINDOWS 10/11 & LINUX",
    hub_desc:
      "One unified frameless 5-card 3D Carousel & Grid workspace for every Cloudiny PS5 Static Recompilation — complete with contract-driven auto-configured builds, smart Fast Update guidance, 1-click PS5 FTP deploy, PC Switch emulator save auto-import (Eden, Ryujinx, Citron, Yuzu & more) with real PS5 usernames, GameBanana Mods, Environment Doctor, and 1-click in-app self-updates. On Windows 10/11, install the shared offline WSL2 + ps5-kit bundle once (future updates apply as a ~450 KB patch); on Linux, run natively (~1.3 MB AppImage).",
    hub_pill_win: "Windows 10/11 · Shared WSL2 + ps5-kit",
    hub_pill_lin: "Linux Native · 1.3 MB AppImage",
    hub_pill_sync: "Fast Updates · Emulator Save Import · 1-Click Self-Update",
    hub_dl_win: "⬇ Windows 10/11 Hub (.zip)",
    hub_dl_lin: "⬇ Linux Hub (.AppImage)",
    hub_repo: "GitHub / Releases ↗",
    hub_shot_badge: "3D Collector Carousel · Windows 10/11 & Linux",
    hero_eyebrow: "NATIVE X86_64-SIE-PS5 · MESA RADV VULKAN 1.4 · ZERO EMULATION",
    hero_title_1: "Native PlayStation 5",
    hero_title_2: "Static Recompilations",
    hero_sub:
      "Open-source static recompilation ports powered by the universal PS5RecompHub (Windows 10/11 & Linux) engineered for real PlayStation 5 hardware — featuring offline SPIR-V shader caches, native Control Decks, DualSense prompts, and all-in-one ShadowMountPlus .ffpkg packaging.",
    cta_explore: "Explore All Ports",
    cta_how_interactive: "How It Works (v1.0.0+ Preview)",
    cta_youtube: "▶ Watch PS5 Footage on YouTube",
    cta_github: "Follow @Cloudiny on GitHub",
    stat_ports: "Native PS5 Ports",
    stat_stars: "GitHub Stars",
    stat_res: "HDMI Vulkan Output",
    stat_pkg: "All-in-One UFS2",
    cat_eyebrow: "COMPATIBILITY & RELEASES",
    cat_title: "PS5 Port Catalog",
    search_ph: "Search title, PPSA, or author...",
    submit_port: "+ Submit Community Port",
    f_all: "All",
    f_official: "Official (Cloudiny)",
    f_community: "Community",
    f_60fps: "60 FPS Native",
    f_fg: "FrameGen / 120Hz",
    f_mods: "GameBanana Mods",
    f_ffpkg: "All-in-One .ffpkg",
    how_eyebrow: "ZERO COPYRIGHTED ASSETS · USER-OWNED DUMPS ONLY",
    how_title: "How PS5RecompHub Works",
    step1_t: "Download PS5RecompHub",
    step1_d:
      "Grab the universal PS5RecompHub for Windows 10/11 (.zip with shared WSL2 + ps5-kit) or Linux (.AppImage). It downloads and runs each port's headless engine automatically with zero manual toolchain setup.",
    step2_t: "Point to Your Legal Dump",
    step2_d:
      "Select your decrypted game folder or .nup/.nx container. PS5RecompHub lifts the binary to native x86_64-sie-ps5, pre-compiles offline SPIR-V shaders, and optionally stages DualSense prompts & GameBanana mods.",
    step3_t: "Deploy to PS5 in One Click",
    step3_d:
      "Pack a verified ShadowMountPlus .ffpkg (UFS2) or deploy loose folders straight to your PS5 over passive FTP and play immediately.",
    flows_eyebrow: "CLEAN-ROOM ARCHITECTURE · EXCALIDRAW PORTAL",
    flows_preview_badge: "PS5RecompHub v1.0.0+ · Preview",
    flows_title: "Interactive Architecture & Flows",
    flows_preview_note: "Applies to PS5RecompHub v1.0.0+ (Coming Soon)",
    flows_btn_runtimes: "7 Universal Runtimes JSON ↗",
    flows_btn_contrib: "Port Contract Guide (CONTRIBUTING_PORTS.md) ↗",
    analogy_1: "Game Dump = Ingredients (Local Only)",
    analogy_2: "PS5RecompHub = Utensils",
    analogy_3: "AI Agent = Chef",
    analogy_4: "JSON & Dump-Free eboot.bin = Recipe",
    flow1_badge: "FLOW 01 · ON-PS5 PIPELINE",
    flow1_t: "Cold Build & Fast Update (On-PS5 Pipeline)",
    flow1_d:
      "ARM64 Lift → Clang 18 → ld.lld <slug>_code.so → SPIR-V shaders, plus 2–4s Fast Update hot-swap and 0 game code inside eboot.bin.",
    flow2_badge: "FLOW 02 · AUTOPILOT API v2",
    flow2_t: "AI Agent API v2 Autopilot Flow",
    flow2_d:
      "1-Call discovery & OpenAPI 3.0.3, atomic SHA-256 hot-swap, autopilot test-run loop, surgical FS 403 vault & 423 Human-Playing Guard.",
    flow3_badge: "FLOW 03 · CLEAN-ROOM PR",
    flow3_t: "DEV Hardware-Verified PR & Universal Eboots",
    flow3_d:
      "7 Universal Runtimes Registry, strict contract validator, ShadowMount+ Title ID collision guard & 5–7 session Proof .zip.",
    flow_open_cta: "Open Interactive Flow →",
    legal_h: "Legal & Preservation Notice:",
    legal_b:
      "No game binaries, ROMs, RomFS assets, decryption keys, or proprietary firmware are hosted or distributed in any Cloudiny repository or PS5RecompHub release. You must legally own and dump your own copy of each game.",
    footer_tag: "PS5 Static Recompilation Projects",
    status_playable: "Playable on PS5",
    status_wip: "WIP · Playable on PS5",
    status_in_progress: "Work in Progress",
    btn_repo: "Repository",
    btn_releases: "Releases",
    btn_release_soon: "Release Soon",
    btn_video: "▶ PS5 Gameplay",
    video_badge: "PS5 Hardware Capture",
    modal_open_yt: "Open on YouTube ↗",
    empty_msg: "No ports match your filter.",
    empty_community_msg: "No community ports published yet — submit yours via Pull Request!",
    origin_official: "Official · by Cloudiny",
    origin_community: "Community · by @{author}",
    origin_community_note: "Third-party maintained",
    lsfg_badge: "LSFG Supported",
    lsfg_tip: "Lossless Scaling Frame Generation (Adaptive 60 Hz)"
  },
  es: {
    nav_hub: "Desktop Hub",
    nav_ports: "Ports",
    nav_how: "Cómo Funciona",
    hub_eyebrow: "HUB UNIVERSAL DE ESCRITORIO · WINDOWS 10/11 Y LINUX",
    hub_desc:
      "Un solo espacio unificado con Carrusel 3D de 5 tarjetas y Cuadrícula para todas las recompilaciones estáticas de PS5 de Cloudiny — con builds autoconfigurados por contrato, guía inteligente de Fast Updates, deploy FTP a PS5 en 1 clic, importación automática de saves de emuladores PC (Eden, Ryujinx, Citron, Yuzu y más) con nombres reales de usuario PS5, Mods de GameBanana, Environment Doctor y auto-update en 1 clic. En Windows 10/11 instala el paquete offline WSL2 + ps5-kit una sola vez (updates futuros pesan ~450 KB); en Linux corre nativo (~1.3 MB AppImage).",
    hub_pill_win: "Windows 10/11 · WSL2 + ps5-kit Compartido",
    hub_pill_lin: "Linux Nativo · 1.3 MB AppImage",
    hub_pill_sync: "Fast Updates · Importador de Saves · Auto-Update en 1 Clic",
    hub_dl_win: "⬇ Hub Windows 10/11 (.zip)",
    hub_dl_lin: "⬇ Hub Linux (.AppImage)",
    hub_repo: "GitHub / Releases ↗",
    hub_shot_badge: "Carrusel 3D · Windows 10/11 y Linux",
    hero_eyebrow: "X86_64-SIE-PS5 NATIVO · MESA RADV VULKAN 1.4 · CERO EMULACIÓN",
    hero_title_1: "Recompilaciones Estáticas",
    hero_title_2: "Nativas para PlayStation 5",
    hero_sub:
      "Ports open-source de recompilación estática impulsados por el PS5RecompHub universal (Windows 10/11 y Linux) diseñados para hardware real de PlayStation 5 — con caché de shaders SPIR-V offline, Control Deck nativo, botones DualSense y empaquetado ShadowMountPlus .ffpkg.",
    cta_explore: "Ver Todos los Ports",
    cta_how_interactive: "Cómo Funciona (v1.0.0+ Preview)",
    cta_youtube: "▶ Ver Gameplay PS5 en YouTube",
    cta_github: "Seguir a @Cloudiny en GitHub",
    stat_ports: "Ports Nativos PS5",
    stat_stars: "Estrellas en GitHub",
    stat_res: "Salida HDMI Vulkan",
    stat_pkg: "Todo-en-Uno UFS2",
    cat_eyebrow: "COMPATIBILIDAD Y DESCARGAS",
    cat_title: "Catálogo de Ports PS5",
    search_ph: "Buscar juego, PPSA o autor...",
    submit_port: "+ Enviar Port Comunitario",
    f_all: "Todos",
    f_official: "Oficiales (Cloudiny)",
    f_community: "Comunidad",
    f_60fps: "60 FPS Nativo",
    f_fg: "FrameGen / 120Hz",
    f_mods: "Mods GameBanana",
    f_ffpkg: "Todo-en-Uno .ffpkg",
    how_eyebrow: "CERO ARCHIVOS CON COPYRIGHT · SOLO DUMPS PROPIOS",
    how_title: "Cómo Funciona PS5RecompHub",
    step1_t: "Descarga PS5RecompHub",
    step1_d:
      "Baja el PS5RecompHub universal para Windows 10/11 (.zip con WSL2 + ps5-kit compartido) o Linux (.AppImage). Descarga y ejecuta automáticamente el motor headless de cada port sin configurar compiladores.",
    step2_t: "Selecciona tu Dump Legal",
    step2_d:
      "Apunta a tu carpeta descifrada o contenedor .nup/.nx del juego. PS5RecompHub compila el binario nativo x86_64-sie-ps5, precompila los shaders SPIR-V offline y prepara botones DualSense y mods de GameBanana.",
    step3_t: "Despliega a tu PS5 en un Clic",
    step3_d:
      "Empaqueta un archivo único ShadowMountPlus .ffpkg (UFS2) verificado o sube las carpetas por FTP pasivo a tu PS5 y juega de inmediato.",
    flows_eyebrow: "ARQUITECTURA CLEAN-ROOM · PORTAL EXCALIDRAW",
    flows_preview_badge: "PS5RecompHub v1.0.0+ · Preview",
    flows_title: "Arquitectura y Flujos Interactivos",
    flows_preview_note: "Aplica a partir de PS5RecompHub v1.0.0+ (Próximamente)",
    flows_btn_runtimes: "7 Runtimes Universales JSON ↗",
    flows_btn_contrib: "Guía del Contrato (CONTRIBUTING_PORTS.md) ↗",
    analogy_1: "Dump del Juego = Ingredientes (Solo Local)",
    analogy_2: "PS5RecompHub = Utensilios",
    analogy_3: "Agente IA = Chef",
    analogy_4: "JSON y eboot.bin sin Dump = Receta",
    flow1_badge: "FLUJO 01 · PIPELINE EN PS5",
    flow1_t: "Cold Build y Fast Update (Pipeline PS5)",
    flow1_d:
      "Lift ARM64 → Clang 18 → ld.lld <slug>_code.so → shaders SPIR-V, más hot-swap Fast Update de 2–4s y 0 código del juego en eboot.bin.",
    flow2_badge: "FLUJO 02 · API AUTOPILOT v2",
    flow2_t: "Flujo Autopilot para Agente IA v2",
    flow2_d:
      "Descubrimiento en 1 llamada y OpenAPI 3.0.3, hot-swap atómico SHA-256, bucle test-run autopilot, FS 403 protegido y guardia 423.",
    flow3_badge: "FLUJO 03 · PR CLEAN-ROOM",
    flow3_t: "DEV PR Verificado en Hardware y Eboots Universales",
    flow3_d:
      "Registro de 7 Runtimes Universales, validador estricto de contrato, guardia ShadowMount+ de Title ID y Proof .zip de 5–7 sesiones.",
    flow_open_cta: "Abrir Diagrama Interactivo →",
    legal_h: "Aviso Legal y de Preservación:",
    legal_b:
      "Ningún repositorio o release de PS5RecompHub de Cloudiny incluye binarios de juegos, ROMs, RomFS, llaves de descifrado ni firmware propietario. Debes poseer y extraer tu propia copia legal de cada juego.",
    footer_tag: "Proyectos de Recompilación Estática PS5",
    status_playable: "Jugable en PS5",
    status_wip: "WIP · Jugable en PS5",
    status_in_progress: "En Desarrollo (WIP)",
    btn_repo: "Repositorio",
    btn_releases: "Releases",
    btn_release_soon: "Release Soon · Próximamente",
    btn_video: "▶ Gameplay PS5",
    video_badge: "Captura Real en PS5",
    modal_open_yt: "Abrir en YouTube ↗",
    empty_msg: "Ningún port coincide con el filtro.",
    empty_community_msg: "Aún no hay ports comunitarios publicados — ¡envía el tuyo por Pull Request!",
    origin_official: "Oficial · por Cloudiny",
    origin_community: "Comunidad · por @{author}",
    origin_community_note: "Mantenido por terceros",
    lsfg_badge: "LSFG Soportado",
    lsfg_tip: "Lossless Scaling Frame Generation (60 Hz Adaptativo)"
  }
};

const LSFG_SUPPORTED_PORTS = new Set([
  "dkb",
  "totk",
  "hwai",
  "fefw",
  "xc3n2",
  "m4b",
  "bayo2",
  "orbitals"
]);

const IS_CODEBERG_HOST =
  typeof window !== "undefined" &&
  (window.location.hostname.endsWith(".codeberg.page") || window.location.hostname === "codeberg.org");

let state = {
  lang: localStorage.getItem("cloudiny_lang") || ((navigator.language || "en").toLowerCase().startsWith("es") ? "es" : "en"),
  filter: "all",
  query: "",
  ports: [],
  starsByRepo: {},
  useCodeberg: IS_CODEBERG_HOST
};

function escapeHtml(val) {
  return String(val ?? "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#39;");
}

function repoHostBase(port) {
  if (port && port.tier === "community") {
    if (state.useCodeberg && port.fallback_repo) return "https://codeberg.org";
    return "https://github.com";
  }
  return state.useCodeberg ? "https://codeberg.org" : "https://github.com";
}

function portRepoSlug(port) {
  if (port && port.tier === "community" && state.useCodeberg && port.fallback_repo) {
    return port.fallback_repo;
  }
  return port ? port.repo || "" : "";
}

function rewriteStaticLinksForMirror() {
  if (!state.useCodeberg) return;
  document.querySelectorAll('a[href^="https://github.com/Cloudiny"]').forEach((a) => {
    const href = a.getAttribute("href") || "";
    const rewritten = href
      .replace("https://github.com/", "https://codeberg.org/")
      .replace("/blob/main/", "/src/branch/main/")
      .replace("/tree/main/", "/src/branch/main/");
    if (rewritten.endsWith("/stargazers")) {
      a.setAttribute("href", rewritten.replace(/\/stargazers$/, "/stars"));
    } else {
      a.setAttribute("href", rewritten);
    }
    if (a.textContent.trim() === "GitHub ↗") {
      a.textContent = "Codeberg ↗";
    } else if (a.textContent.trim() === "github.com/Cloudiny") {
      a.textContent = "codeberg.org/Cloudiny";
    } else if (a.dataset.i18n === "hub_repo") {
      a.textContent = "Codeberg / Releases ↗";
    } else if (a.dataset.i18n === "cta_github") {
      a.textContent = state.lang === "es" ? "Seguir a @Cloudiny en Codeberg" : "Follow @Cloudiny on Codeberg";
    }
  });
}

function t(key) {
  return (I18N[state.lang] && I18N[state.lang][key]) || I18N.en[key] || key;
}

function applyI18n() {
  document.documentElement.lang = state.lang;
  document.querySelectorAll("[data-i18n]").forEach((el) => {
    const key = el.dataset.i18n;
    const officialCount = state.ports.filter((p) => p.tier !== "community").length;
    const communityCount = state.ports.filter((p) => p.tier === "community").length;
    if (key === "f_all" && state.ports.length > 0) {
      el.textContent = `${t(key)} (${state.ports.length})`;
    } else if (key === "f_official" && officialCount > 0) {
      el.textContent = `${t(key)} (${officialCount})`;
    } else if (key === "f_community") {
      el.textContent = `${t(key)} (${communityCount})`;
    } else {
      el.textContent = t(key);
    }
  });
  document.querySelectorAll("[data-i18n-placeholder]").forEach((el) => {
    el.placeholder = t(el.dataset.i18nPlaceholder);
  });
  document.querySelectorAll(".lang-btn").forEach((btn) => {
    btn.classList.toggle("active", btn.dataset.lang === state.lang);
  });
  rewriteStaticLinksForMirror();
  renderPorts();
}

function renderPorts() {
  const grid = document.getElementById("ports-grid");
  const q = state.query.trim().toLowerCase();
  const filtered = state.ports.filter((p) => {
    if (state.filter === "official" && p.tier === "community") return false;
    if (state.filter === "community" && p.tier !== "community") return false;
    if (
      state.filter !== "all" &&
      state.filter !== "official" &&
      state.filter !== "community" &&
      !(p.badges || []).includes(state.filter)
    ) {
      return false;
    }
    if (!q) return true;
    const lsfgTag = LSFG_SUPPORTED_PORTS.has(String(p.id || "").toLowerCase()) ? " lsfg lossless" : "";
    const hay = `${p.name} ${p.title_id} ${p.series} ${p.author || "Cloudiny"} ${p.resolution} ${p.fps} ${p.summary_en || ""} ${p.summary_es || ""}${lsfgTag}`.toLowerCase();
    return hay.includes(q);
  });

  if (!filtered.length) {
    const msg = state.filter === "community" && !q ? t("empty_community_msg") : t("empty_msg");
    grid.innerHTML = `<p style="color: var(--muted); grid-column: 1/-1; text-align: center; padding: 32px 0;">${escapeHtml(msg)}</p>`;
    return;
  }

  grid.innerHTML = filtered
    .map((p) => {
      const isCommunity = p.tier === "community";
      const summary = (state.lang === "es" && p.summary_es ? p.summary_es : p.summary_en) || "";
      const highlights = (state.lang === "es" && Array.isArray(p.highlights_es) && p.highlights_es.length ? p.highlights_es : p.highlights_en) || [];
      const hasRepo = Boolean(p.repo) && !p.release_soon;
      const slug = portRepoSlug(p);
      const repoUrl = hasRepo ? `${repoHostBase(p)}/${slug}` : "";
      const relUrl = hasRepo ? `${repoUrl}/releases` : "";
      const stars = hasRepo ? state.starsByRepo[(p.repo || "").toLowerCase()] : undefined;
      const starHtml = typeof stars === "number" ? `<span class="star-pill">★ ${stars}</span>` : "";
      const statusHtml =
        p.status === "wip" && p.release_soon
          ? `<span class="status-pill status-pill-wip">${t("status_in_progress")}</span>`
          : p.status === "wip"
            ? `<span class="status-pill status-pill-wip">${t("status_wip")}</span>`
            : `<span class="status-pill">${t("status_playable")}</span>`;
      const videoThumb = p.youtube_id
        ? `
          <button type="button" class="card-video-wrap" data-yt-id="${escapeHtml(p.youtube_id)}" data-yt-title="${escapeHtml(p.name)} (${escapeHtml(p.title_id)})" aria-label="${t("btn_video")} — ${escapeHtml(p.name)}">
            <img class="card-video-img" src="https://i.ytimg.com/vi/${encodeURIComponent(p.youtube_id)}/hqdefault.jpg" alt="${escapeHtml(p.name)} PS5 Gameplay" loading="lazy" />
            <span class="card-video-play" aria-hidden="true">▶</span>
            <span class="card-video-badge">${t("video_badge")}</span>
          </button>
        `
        : "";
      const videoAction = p.youtube_id
        ? `<button type="button" class="card-btn card-btn-yt" data-yt-id="${escapeHtml(p.youtube_id)}" data-yt-title="${escapeHtml(p.name)} (${escapeHtml(p.title_id)})">${t("btn_video")}</button>`
        : "";
      const repoActions = hasRepo
        ? `
              <a class="card-btn card-btn-repo" href="${escapeHtml(repoUrl)}" target="_blank" rel="noopener noreferrer">${t("btn_repo")} ↗</a>
              <a class="card-btn card-btn-rel" href="${escapeHtml(relUrl)}" target="_blank" rel="noopener noreferrer">${t("btn_releases")} ↗</a>
          `
        : `
              <span class="card-btn card-btn-soon" aria-disabled="true">${t("btn_release_soon")}</span>
          `;

      const cleanAuthor = String(p.author || "Cloudiny").replace(/^@+/, "");
      const authorUrl =
        isCommunity && p.author_url && /^https:\/\/(github\.com|codeberg\.org)\//.test(p.author_url)
          ? p.author_url
          : isCommunity
            ? `https://github.com/${encodeURIComponent((p.repo || cleanAuthor).split("/")[0])}`
            : state.useCodeberg
              ? "https://codeberg.org/Cloudiny"
              : "https://github.com/Cloudiny";
      const originLabel = isCommunity
        ? t("origin_community").replace("{author}", cleanAuthor)
        : t("origin_official");
      const originHtml = isCommunity
        ? `
            <div class="card-origin-bar">
              <a class="origin-pill origin-pill-community" href="${escapeHtml(authorUrl)}" target="_blank" rel="noopener noreferrer">◆ ${escapeHtml(originLabel)} ↗</a>
              <span class="origin-note">${escapeHtml(t("origin_community_note"))}</span>
            </div>
          `
        : `
            <div class="card-origin-bar">
              <a class="origin-pill origin-pill-official" href="${escapeHtml(authorUrl)}" target="_blank" rel="noopener noreferrer">★ ${escapeHtml(originLabel)}</a>
            </div>
          `;

      return `
        <article class="port-card" style="--card-accent: ${escapeHtml(p.accent || "#1a75ff")}; --card-accent2: ${escapeHtml(p.accent2 || "#f5c542")};">
          <div class="card-banner">
            <div class="card-top-row">
              <span class="tid-pill">${escapeHtml(p.title_id)}</span>
              <div style="display:flex; gap:6px; align-items:center;">
                ${starHtml}
                ${statusHtml}
              </div>
            </div>
            <h3 class="card-title">${escapeHtml(p.name)}</h3>
            <div class="card-series">${escapeHtml(p.series)}</div>
          </div>
          ${videoThumb}
          <div class="card-body">
            <div class="spec-row">
              <span class="spec-chip">${escapeHtml(p.resolution)}</span>
              <span class="spec-chip">${escapeHtml(p.fps)}</span>
              ${LSFG_SUPPORTED_PORTS.has(String(p.id || "").toLowerCase()) ? `<span class="spec-chip spec-chip-lsfg" title="${escapeHtml(t("lsfg_tip"))}">⚡ ${escapeHtml(t("lsfg_badge"))}</span>` : ""}
              ${(p.badges || []).includes("mods") ? `<span class="spec-chip">GameBanana Mods</span>` : ""}
              ${(p.badges || []).includes("ffpkg") ? `<span class="spec-chip">.ffpkg UFS2</span>` : ""}
            </div>
            <p class="card-summary">${escapeHtml(summary)}</p>
            <ul class="card-list">
              ${highlights.map((h) => `<li>${escapeHtml(h)}</li>`).join("")}
            </ul>
            <div class="card-actions">
              ${videoAction}
              ${repoActions}
            </div>
            ${originHtml}
          </div>
        </article>
      `;
    })
    .join("");
}

const HUB_REPO = "cloudiny/ps5-recomp-windows";

async function fetchLiveStars() {
  const portRepos = new Set(state.ports.filter((p) => p.repo && !p.release_soon).map((p) => p.repo.toLowerCase()));
  const countedRepos = new Set([...portRepos, HUB_REPO]);

  const applyRepos = (repos, starField) => {
    let total = 0;
    for (const r of repos) {
      const full = (r.full_name || "").toLowerCase();
      if (countedRepos.has(full)) {
        const count = Number(r[starField] || 0);
        state.starsByRepo[full] = count;
        total += count;
      }
    }
    const hubStars = state.starsByRepo[HUB_REPO];
    const hubStarsEl = document.getElementById("hub-stars");
    if (hubStarsEl && typeof hubStars === "number" && hubStars > 0) {
      hubStarsEl.textContent = `★ ${hubStars}`;
    }
    if (total > 0) {
      document.getElementById("stat-stars").textContent = String(total);
    }
    renderPorts();
  };

  try {
    const res = await fetch("https://api.github.com/users/Cloudiny/repos?per_page=100");
    if (res.ok) {
      const repos = await res.json();
      if (Array.isArray(repos)) {
        applyRepos(repos, "stargazers_count");
        return;
      }
    }
    throw new Error("GitHub API unavailable");
  } catch (_) {
    try {
      const cbRes = await fetch("https://codeberg.org/api/v1/users/Cloudiny/repos?limit=50");
      if (cbRes.ok) {
        state.useCodeberg = true;
        rewriteStaticLinksForMirror();
        const cbRepos = await cbRes.json();
        if (Array.isArray(cbRepos)) {
          applyRepos(cbRepos, "stars_count");
        }
      }
    } catch (_2) {
      // Graceful offline fallback
    }
  }
}

function openVideoModal(ytId, title) {
  const modal = document.getElementById("video-modal");
  const iframe = document.getElementById("video-modal-iframe");
  const titleEl = document.getElementById("video-modal-title");
  const ytLink = document.getElementById("video-modal-yt");
  if (!modal || !iframe || !titleEl || !ytLink) {
    window.open(`https://www.youtube.com/watch?v=${encodeURIComponent(ytId)}`, "_blank", "noopener,noreferrer");
    return;
  }
  titleEl.textContent = title || "PS5 Hardware Gameplay";
  ytLink.href = `https://www.youtube.com/watch?v=${encodeURIComponent(ytId)}`;
  iframe.src = `https://www.youtube.com/embed/${encodeURIComponent(ytId)}?autoplay=1&rel=0`;
  modal.hidden = false;
}

function closeVideoModal() {
  const modal = document.getElementById("video-modal");
  const iframe = document.getElementById("video-modal-iframe");
  if (!modal || modal.hidden) return;
  iframe.src = "";
  modal.hidden = true;
}

async function init() {
  document.getElementById("year").textContent = String(new Date().getFullYear());

  document.getElementById("ports-grid").addEventListener("click", (e) => {
    const trigger = e.target.closest("[data-yt-id]");
    if (trigger) {
      openVideoModal(trigger.dataset.ytId, trigger.dataset.ytTitle);
    }
  });

  document.querySelectorAll("[data-close-modal]").forEach((el) => {
    el.addEventListener("click", closeVideoModal);
  });
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape") closeVideoModal();
  });

  document.querySelectorAll(".lang-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      state.lang = btn.dataset.lang;
      localStorage.setItem("cloudiny_lang", state.lang);
      applyI18n();
    });
  });

  document.querySelectorAll(".filter-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      state.filter = btn.dataset.filter;
      document.querySelectorAll(".filter-btn").forEach((b) => b.classList.toggle("active", b === btn));
      renderPorts();
    });
  });

  document.getElementById("search-input").addEventListener("input", (e) => {
    state.query = e.target.value || "";
    renderPorts();
  });

  const res = await fetch("data/ports.json?v=10", { cache: "no-cache" });
  const officialRaw = await res.json();
  const official = (Array.isArray(officialRaw) ? officialRaw : []).map((p) => ({
    ...p,
    tier: "official",
    author: "Cloudiny"
  }));
  const officialIds = new Set(official.map((p) => String(p.id || "").toLowerCase()));
  const officialTids = new Set(official.map((p) => String(p.title_id || "").toUpperCase()));

  let community = [];
  try {
    const cRes = await fetch("data/community_ports.json?v=9", { cache: "no-cache" });
    if (cRes.ok) {
      const cRaw = await cRes.json();
      if (Array.isArray(cRaw)) {
        community = cRaw
          .filter(
            (p) =>
              p &&
              typeof p === "object" &&
              !officialIds.has(String(p.id || "").toLowerCase()) &&
              !officialTids.has(String(p.title_id || "").toUpperCase())
          )
          .map((p) => ({
            ...p,
            tier: "community",
            author: String(p.author || "Community").replace(/^@+/, "")
          }));
      }
    }
  } catch (_) {
    // Optional community catalog fallback
  }

  state.ports = [...official, ...community];
  document.getElementById("stat-ports").textContent = String(state.ports.length);
  applyI18n();
  fetchLiveStars();
}

init();
