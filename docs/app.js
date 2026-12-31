/* ==========================================================================
   LOOTRUSH · MOTOR INTERACTIVO MULTIJUEGO (VANILLA ES6+)
   100% autonomo desde #lootrush-config (funciona en file://, local y GitHub Pages).
   ========================================================================== */

(() => {
  "use strict";

  const STORAGE_KEY_PAYMENT = "lootrush_payment_method";
  const STORAGE_KEY_IDS = "lootrush_saved_ids_v1";
  const ROBLOX_DEMO_CODE = "LOOT-RBLX-2026";
  const TOAST_DURATION_MS = 2600;

  // ==========================================================================
  // UTILIDADES
  // ==========================================================================
  function formatMiles(num) {
    const entero = Math.round(Number(num) || 0);
    return entero.toString().replace(/\B(?=(\d{3})+(?!\d))/g, ".");
  }

  function normalizeText(value) {
    return String(value || "")
      .toLowerCase()
      .normalize("NFD")
      .replace(/[\u0300-\u036f]/g, "")
      .trim();
  }

  function readStorage(key) {
    try {
      return window.localStorage.getItem(key);
    } catch {
      return null;
    }
  }

  function writeStorage(key, value) {
    try {
      window.localStorage.setItem(key, value);
    } catch {
      // Modo privado o storage bloqueado
    }
  }

  function loadConfig() {
    const el = document.getElementById("lootrush-config");
    if (!el || !el.textContent) {
      return {
        brand_name: "LootRush",
        whatsapp_number: "573022174416",
        default_game_id: "free-fire",
        default_payment_id: "nequi",
        payment_methods: [],
        games: [],
      };
    }
    try {
      return JSON.parse(el.textContent);
    } catch {
      return {
        brand_name: "LootRush",
        whatsapp_number: "573022174416",
        default_game_id: "free-fire",
        default_payment_id: "nequi",
        payment_methods: [],
        games: [],
      };
    }
  }

  function loadSavedIds() {
    const raw = readStorage(STORAGE_KEY_IDS);
    if (!raw) return {};
    try {
      const parsed = JSON.parse(raw);
      return parsed && typeof parsed === "object" ? parsed : {};
    } catch {
      return {};
    }
  }

  function persistSavedIds() {
    try {
      writeStorage(STORAGE_KEY_IDS, JSON.stringify(state.deliveryInputsByGame));
    } catch {
      // Ignorar si storage falla
    }
  }

  function hexToRgb(hex) {
    const clean = String(hex || "#00d9ff").replace("#", "");
    const full = clean.length === 3
      ? clean.split("").map((c) => c + c).join("")
      : clean.padEnd(6, "0").slice(0, 6);
    const num = parseInt(full, 16);
    return {
      r: (num >> 16) & 255,
      g: (num >> 8) & 255,
      b: num & 255,
    };
  }

  // ==========================================================================
  // ESTADO CENTRAL
  // ==========================================================================
  const config = loadConfig();
  const gamesById = new Map((config.games || []).map((g) => [g.id, g]));
  const paymentsById = new Map((config.payment_methods || []).map((m) => [m.id, m]));

  const state = {
    activeGameId: config.default_game_id || (config.games[0] && config.games[0].id) || "",
    activeCategory: "todos",
    packageSearch: "",
    selectedPackageId: null,
    paymentId: config.default_payment_id || "nequi",
    // Memoria persistente de IDs por juego en el dispositivo del cliente
    deliveryInputsByGame: loadSavedIds(),
    activeModal: null,
    lastFocusedEl: null,
    copyTimer: null,
    simStep: 1,
    simTimers: [],
    particleRgb: hexToRgb("#ff6b1a"),
  };

  // ==========================================================================
  // REFERENCIAS DOM
  // ==========================================================================
  const dom = {
    body: document.body,
    gameSearch: document.getElementById("game-search"),
    gameSearchClear: document.getElementById("game-search-clear"),
    gamesSelector: document.getElementById("games-selector"),
    gameCards: Array.from(document.querySelectorAll(".game-card[data-game-id]")),
    gamesEmpty: document.getElementById("games-empty"),

    activeGameCover: document.getElementById("active-game-cover"),
    activeGameIcon: document.getElementById("active-game-icon"),
    activeGameBadge: document.getElementById("active-game-badge"),
    activeGameDeliveryPill: document.getElementById("active-game-delivery-pill"),
    activeGameName: document.getElementById("active-game-name"),
    activeGameTagline: document.getElementById("active-game-tagline"),
    bannerTutorialBtn: document.getElementById("banner-tutorial-btn"),

    packagesSubtitle: document.getElementById("packages-subtitle"),
    categoryTabs: document.getElementById("category-tabs"),
    packageSearch: document.getElementById("package-search"),
    packageSearchClear: document.getElementById("package-search-clear"),
    catalogLiveStatus: document.getElementById("catalog-live-status"),
    packagesGrid: document.getElementById("packages-grid"),
    packagesEmpty: document.getElementById("packages-empty"),
    packagesResetBtn: document.getElementById("packages-reset-btn"),

    step1Packages: document.getElementById("step-1-packages"),
    step2Delivery: document.getElementById("step-2-delivery"),
    stepBadge1: document.getElementById("step-badge-1"),
    stepBadge2: document.getElementById("step-badge-2"),
    stepBadge3: document.getElementById("step-badge-3"),
    savedIdChip: document.getElementById("saved-id-chip"),
    bgParticles: document.getElementById("bg-particles"),
    deliveryStepTitle: document.getElementById("delivery-step-title"),
    deliveryStepSub: document.getElementById("delivery-step-sub"),
    panelDirectUid: document.getElementById("delivery-direct-uid"),
    panelDirectZone: document.getElementById("delivery-direct-uid-zone"),
    panelPinCode: document.getElementById("delivery-pin-code"),

    labelUid: document.getElementById("label-uid"),
    inputUid: document.getElementById("input-uid"),
    errorUid: document.getElementById("error-uid"),
    helpUid: document.getElementById("help-uid"),

    labelZoneUid: document.getElementById("label-zone-uid"),
    inputZoneUid: document.getElementById("input-zone-uid"),
    errorZoneUid: document.getElementById("error-zone-uid"),
    labelZoneServer: document.getElementById("label-zone-server"),
    inputZoneServer: document.getElementById("input-zone-server"),
    errorZoneServer: document.getElementById("error-zone-server"),
    helpZone: document.getElementById("help-zone"),

    pinBadgeText: document.getElementById("pin-badge-text"),
    pinSummaryText: document.getElementById("pin-summary-text"),
    openTutorialBtn: document.getElementById("open-tutorial-btn"),

    paymentCards: Array.from(document.querySelectorAll(".payment-card[data-payment-id]")),
    modalPaymentPills: Array.from(document.querySelectorAll(".modal-pay-pill[data-modal-payment-id]")),

    stickyBar: document.getElementById("sticky-bar"),
    stickyCoinIcon: document.getElementById("sticky-coin-icon"),
    stickyGame: document.getElementById("sticky-game"),
    stickyPackage: document.getElementById("sticky-package"),
    stickyPrice: document.getElementById("sticky-price"),
    stickyPayment: document.getElementById("sticky-payment"),
    stickyDeliveryStatus: document.getElementById("sticky-delivery-status"),
    stickyClearBtn: document.getElementById("sticky-clear-btn"),
    stickyOrderBtn: document.getElementById("sticky-order-btn"),

    orderModal: document.getElementById("order-modal"),
    modalCloseBtn: document.getElementById("modal-close-btn"),
    modalPackageSummary: document.getElementById("modal-package-summary"),
    modalMessagePreview: document.getElementById("modal-message-preview"),
    modalCopyBtn: document.getElementById("modal-copy-btn"),
    modalCopyLabel: document.getElementById("modal-copy-label"),
    modalWhatsappLink: document.getElementById("modal-whatsapp-link"),

    tutorialModal: document.getElementById("tutorial-modal"),
    tutorialCloseBtn: document.getElementById("tutorial-close-btn"),
    tutorialOkBtn: document.getElementById("tutorial-ok-btn"),
    tutorialModalKicker: document.getElementById("tutorial-modal-kicker"),
    tutorialModalTitle: document.getElementById("tutorial-modal-title"),
    tutorialModalSubtitle: document.getElementById("tutorial-modal-subtitle"),
    tutorialGenericView: document.getElementById("tutorial-generic-view"),
    tutorialRobloxSim: document.getElementById("tutorial-roblox-sim"),
    tutorialModalFooter: document.getElementById("tutorial-modal-footer"),
    tutorialStepsList: document.getElementById("tutorial-steps-list"),
    tutorialDemoCode: document.getElementById("tutorial-demo-code"),
    tutorialOfficialLink: document.getElementById("tutorial-official-link"),
    tutorialOfficialLabel: document.getElementById("tutorial-official-label"),

    simStepPills: Array.from(document.querySelectorAll(".sim-step-pill[data-sim-goto]")),
    simScreens: Array.from(document.querySelectorAll(".sim-screen[data-sim-screen]")),
    simNextTo2Btn: document.getElementById("sim-next-to-2"),
    simCodeInput: document.getElementById("sim-code-input"),
    simRedeemBtn: document.getElementById("sim-redeem-btn"),
    simDemoBtn: document.getElementById("sim-demo-btn"),
    simReplayBtn: document.getElementById("sim-replay-btn"),

    navLinks: Array.from(document.querySelectorAll(".nav-link[data-nav-target]")),
    faqTriggers: Array.from(document.querySelectorAll(".faq-trigger")),
    toastContainer: document.getElementById("toast-container"),
  };

  // ==========================================================================
  // HELPERS DE ESTADO
  // ==========================================================================
  function getActiveGame() {
    return gamesById.get(state.activeGameId) || config.games[0];
  }

  function getSelectedPackage() {
    const game = getActiveGame();
    if (!game || !state.selectedPackageId) return null;
    return game.packages.find((p) => p.id === state.selectedPackageId) || null;
  }

  function getActivePayment() {
    return paymentsById.get(state.paymentId) || config.payment_methods[0] || {
      id: "nequi",
      name: "Nequi",
    };
  }

  function getGameInputs(gameId) {
    if (!state.deliveryInputsByGame[gameId]) {
      state.deliveryInputsByGame[gameId] = { uid: "", zone: "" };
    }
    return state.deliveryInputsByGame[gameId];
  }

  function setSvgUse(svgEl, iconId) {
    if (!svgEl) return;
    svgEl.innerHTML = `<use href="#${iconId}"></use>`;
  }

  // ==========================================================================
  // TOASTS
  // ==========================================================================
  function showToast(text, type = "info") {
    if (!dom.toastContainer) return;

    const toast = document.createElement("div");
    toast.className = `toast${type === "success" ? " toast--success" : type === "warning" ? " toast--warning" : ""}`;
    toast.setAttribute("role", "status");

    const dot = document.createElement("span");
    dot.className = "toast-dot";
    dot.setAttribute("aria-hidden", "true");

    const msg = document.createElement("span");
    msg.textContent = text;

    toast.append(dot, msg);
    dom.toastContainer.appendChild(toast);

    window.setTimeout(() => {
      toast.classList.add("is-leaving");
      window.setTimeout(() => toast.remove(), 240);
    }, TOAST_DURATION_MS);
  }

  // ==========================================================================
  // MOTOR DE ENTREGA DINAMICA (direct_uid | direct_uid_zone | pin_code)
  // ==========================================================================
  function clearDeliveryErrors() {
    [
      [dom.inputUid, dom.errorUid],
      [dom.inputZoneUid, dom.errorZoneUid],
      [dom.inputZoneServer, dom.errorZoneServer],
    ].forEach(([input, err]) => {
      if (input) input.classList.remove("is-invalid");
      if (err) {
        err.hidden = true;
        err.textContent = "";
      }
    });
  }

  function renderDeliverySection(game) {
    clearDeliveryErrors();
    const saved = getGameInputs(game.id);
    const dtype = game.delivery_type;

    dom.panelDirectUid.hidden = dtype !== "direct_uid";
    dom.panelDirectZone.hidden = dtype !== "direct_uid_zone";
    dom.panelPinCode.hidden = dtype !== "pin_code";

    if (dom.bannerTutorialBtn) {
      dom.bannerTutorialBtn.hidden = dtype !== "pin_code";
    }

    if (dtype === "direct_uid") {
      const fields = game.delivery_fields || {};
      dom.deliveryStepTitle.textContent = "Ingresa tu ID de jugador";
      dom.deliveryStepSub.textContent =
        "Recarga directa a tu cuenta sin contraseñas. Verifica bien los números antes de pedir.";
      dom.labelUid.innerHTML = `${fields.uid_label || "ID de jugador"} <span class="req-mark">*</span>`;
      dom.inputUid.placeholder = fields.uid_placeholder || "Ingresa tu ID de jugador";
      dom.inputUid.inputMode = fields.uid_inputmode || "text";
      dom.inputUid.value = saved.uid;
      dom.helpUid.querySelector("span").textContent = fields.uid_help || "";
    } else if (dtype === "direct_uid_zone") {
      const fields = game.delivery_fields || {};
      dom.deliveryStepTitle.textContent = "Ingresa tu User ID y Server ID";
      dom.deliveryStepSub.textContent =
        "Este juego requiere ambos datos para enviar la recarga correctamente.";
      dom.labelZoneUid.innerHTML = `${fields.uid_label || "User ID"} <span class="req-mark">*</span>`;
      dom.inputZoneUid.placeholder = fields.uid_placeholder || "Ej: 123456789";
      dom.inputZoneUid.value = saved.uid;

      dom.labelZoneServer.innerHTML = `${fields.zone_label || "Server ID"} <span class="req-mark">*</span>`;
      dom.inputZoneServer.placeholder = fields.zone_placeholder || "Ej: 5234";
      dom.inputZoneServer.value = saved.zone;

      dom.helpZone.querySelector("span").textContent = fields.uid_help || "";
    } else if (dtype === "pin_code") {
      const tut = game.pin_tutorial || {};
      dom.deliveryStepTitle.textContent = "Entrega por Código PIN Oficial";
      dom.deliveryStepSub.textContent =
        "No necesitas escribir ningún ID ni contraseña. Recibes tu código digital por WhatsApp.";
      dom.pinBadgeText.querySelector("span").textContent =
        tut.badge || "Entrega por Código PIN Oficial (Sin contraseñas)";
      dom.pinSummaryText.textContent = tut.summary || "";
    }
  }

  function validateDelivery(game, { showErrors = false } = {}) {
    const saved = getGameInputs(game.id);
    const dtype = game.delivery_type;

    if (dtype === "pin_code") {
      return { valid: true, summary: "Código PIN Oficial (Sin ID)" };
    }

    if (dtype === "direct_uid") {
      const uid = saved.uid.trim();
      if (uid.length < 4) {
        if (showErrors) {
          dom.inputUid.classList.add("is-invalid");
          dom.errorUid.textContent = "Ingresa un ID de jugador válido (mínimo 4 caracteres).";
          dom.errorUid.hidden = false;
          dom.step2Delivery.scrollIntoView({ behavior: "smooth", block: "center" });
          dom.inputUid.focus();
          showToast("Completa tu ID de jugador antes de pedir.", "warning");
        }
        return { valid: false, summary: "Falta ingresar tu ID" };
      }
      return { valid: true, summary: `ID: ${uid}` };
    }

    if (dtype === "direct_uid_zone") {
      const uid = saved.uid.trim();
      const zone = saved.zone.trim();
      let valid = true;
      let firstInvalid = null;

      if (uid.length < 4) {
        valid = false;
        firstInvalid = dom.inputZoneUid;
        if (showErrors) {
          dom.inputZoneUid.classList.add("is-invalid");
          dom.errorZoneUid.textContent = "Ingresa tu User ID válido.";
          dom.errorZoneUid.hidden = false;
        }
      }
      if (zone.length < 2) {
        valid = false;
        if (!firstInvalid) firstInvalid = dom.inputZoneServer;
        if (showErrors) {
          dom.inputZoneServer.classList.add("is-invalid");
          dom.errorZoneServer.textContent = "Ingresa tu Server ID (el número entre paréntesis).";
          dom.errorZoneServer.hidden = false;
        }
      }

      if (!valid && showErrors) {
        dom.step2Delivery.scrollIntoView({ behavior: "smooth", block: "center" });
        if (firstInvalid) firstInvalid.focus();
        showToast("Completa tu User ID y Server ID antes de pedir.", "warning");
      }

      return valid
        ? { valid: true, summary: `ID: ${uid} (${zone})` }
        : { valid: false, summary: "Falta User ID / Server ID" };
    }

    return { valid: true, summary: "" };
  }

  // ==========================================================================
  // RENDERIZADO DE CATEGORIAS Y PAQUETES DEL JUEGO ACTIVO
  // ==========================================================================
  function renderCategoryTabs(game) {
    dom.categoryTabs.innerHTML = "";
    const cats = game.categories || [];
    const showAll = cats.length > 1;

    if (showAll) {
      const allBtn = document.createElement("button");
      allBtn.type = "button";
      allBtn.className = `filter-tab${state.activeCategory === "todos" ? " is-active" : ""}`;
      allBtn.setAttribute("role", "tab");
      allBtn.setAttribute("aria-selected", String(state.activeCategory === "todos"));
      allBtn.dataset.filter = "todos";
      allBtn.innerHTML = `Todos <span class="tab-count">${game.package_count}</span>`;
      dom.categoryTabs.appendChild(allBtn);
    }

    cats.forEach((cat) => {
      const isSelected = showAll
        ? state.activeCategory === cat.id
        : true;
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = `filter-tab${isSelected ? " is-active" : ""}`;
      btn.setAttribute("role", "tab");
      btn.setAttribute("aria-selected", String(isSelected));
      btn.dataset.filter = cat.id;
      btn.innerHTML = `${cat.label} <span class="tab-count">${cat.count}</span>`;
      dom.categoryTabs.appendChild(btn);
    });
  }

  const ROBLOX_TIER_LABELS = {
    basicos: "Básico",
    populares: "Popular",
    pro: "Pro",
  };

  function renderPackages(game, { animate = false } = {}) {
    const query = normalizeText(state.packageSearch);
    const cats = game.categories || [];
    const filterByCat = cats.length > 1 && state.activeCategory !== "todos" && !query;
    const isRoblox = game.id === "roblox";

    const filtered = game.packages.filter((pkg) => {
      if (filterByCat && pkg.category !== state.activeCategory) {
        return false;
      }
      if (query) {
        const haystack = normalizeText(
          `${pkg.label} ${pkg.amount} ${pkg.price_cop} ${formatMiles(pkg.price_cop)} ${pkg.tag}`
        );
        return haystack.includes(query);
      }
      return true;
    });

    dom.packagesGrid.innerHTML = "";

    filtered.forEach((pkg, idx) => {
      const isSelected = pkg.id === state.selectedPackageId;
      const tierClass = isRoblox ? ` tier-${pkg.category}` : "";
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = `package-card${tierClass}${pkg.tag ? " is-featured" : ""}${isSelected ? " is-selected" : ""}${animate ? " is-revealing" : ""}`;
      if (animate) {
        btn.style.setProperty("--stagger-index", String(Math.min(idx, 10)));
      }
      btn.dataset.packageId = pkg.id;
      btn.setAttribute("aria-pressed", String(isSelected));

      const pkgIcon = pkg.icon_id || game.currency_icon_id;
      const tagHtml = pkg.tag ? `<span class="badge-featured">★ ${pkg.tag}</span>` : "";
      const tierPillHtml = isRoblox
        ? `<span class="package-top"><span class="package-tier-pill">${ROBLOX_TIER_LABELS[pkg.category] || pkg.category}</span></span>`
        : "";
      const amountHtml = isRoblox
        ? `
          <span class="package-amount">
            <svg class="coin-icon" aria-hidden="true"><use href="#${pkgIcon}"></use></svg>
            <span class="robux-number">${pkg.amount}</span>
            <span class="robux-unit">Robux</span>
          </span>`
        : `
          <span class="package-amount">
            <svg class="coin-icon" aria-hidden="true"><use href="#${pkgIcon}"></use></svg>
            <span class="package-label">${pkg.label}</span>
          </span>`;

      btn.innerHTML = `
        <span class="card-spotlight" aria-hidden="true"></span>
        ${tagHtml}
        <span class="badge-selected" aria-hidden="true">✓ Elegido</span>
        ${tierPillHtml}
        ${amountHtml}
        <span class="package-divider" aria-hidden="true"></span>
        <span class="package-price">
          <span class="price-symbol">$</span>
          <span class="price-amount">${formatMiles(pkg.price_cop)}</span>
          <span class="price-currency">COP</span>
        </span>
        <span class="package-action-hint">${isSelected ? "Seleccionado · Toca para quitar" : "Toca para elegir"}</span>
      `;

      dom.packagesGrid.appendChild(btn);
    });

    const hasResults = filtered.length > 0;
    dom.packagesGrid.hidden = !hasResults;
    dom.packagesEmpty.hidden = hasResults;

    if (dom.catalogLiveStatus) {
      dom.catalogLiveStatus.textContent = hasResults
        ? `Mostrando ${filtered.length} paquete${filtered.length === 1 ? "" : "s"} de ${game.name}`
        : `Sin resultados en ${game.name}`;
    }
  }

  // ==========================================================================
  // CAMBIO DE JUEGO ACTIVO
  // ==========================================================================
  function selectGame(gameId, { notify = false, scrollToStore = false } = {}) {
    const game = gamesById.get(gameId);
    if (!game) return;

    state.activeGameId = game.id;
    state.activeCategory = game.categories.length > 1 ? "todos" : (game.categories[0]?.id || "todos");
    state.packageSearch = "";
    state.selectedPackageId = null;

    if (dom.packageSearch) dom.packageSearch.value = "";
    if (dom.packageSearchClear) dom.packageSearchClear.hidden = true;

    // Acento dinamico de color del juego y del fondo interactivo
    dom.body.dataset.activeGame = game.id;
    dom.body.style.setProperty("--game-accent", game.theme_color);
    dom.body.style.setProperty("--game-accent-2", game.theme_secondary);
    state.particleRgb = hexToRgb(game.theme_color);

    // Estado activo en selector visual de juegos
    dom.gameCards.forEach((card) => {
      const active = card.dataset.gameId === game.id;
      card.classList.toggle("is-active", active);
      card.setAttribute("aria-selected", String(active));
    });

    // Banner del juego activo (portada + fallback SVG)
    setSvgUse(dom.activeGameIcon, game.icon_id);
    if (dom.activeGameCover) {
      if (game.cover_image) {
        dom.activeGameCover.src = `${game.cover_image}?v=3`;
        dom.activeGameCover.hidden = false;
        if (dom.activeGameIcon) dom.activeGameIcon.hidden = true;
      } else {
        dom.activeGameCover.hidden = true;
        if (dom.activeGameIcon) dom.activeGameIcon.hidden = false;
      }
    }
    setSvgUse(dom.stickyCoinIcon, game.currency_icon_id);
    dom.activeGameBadge.textContent = game.badge || "Disponible";
    dom.activeGameDeliveryPill.textContent = game.delivery_pill;
    dom.activeGameDeliveryPill.hidden =
      Boolean(game.badge) && game.badge.trim().toLowerCase() === String(game.delivery_pill || "").trim().toLowerCase();
    dom.activeGameName.textContent = game.name;
    dom.activeGameTagline.textContent = game.tagline;
    dom.packagesSubtitle.textContent = `Toca el paquete de ${game.currency_name} que deseas recargar.`;

    renderCategoryTabs(game);
    renderPackages(game, { animate: notify });
    renderDeliverySection(game);
    updateStepProgress();
    updateStickyBar();

    if (notify) {
      showToast(`Catálogo cargado: ${game.short_name} (${game.package_count} paquetes)`, "info");
    }

    if (scrollToStore && window.innerWidth < 900) {
      const banner = document.getElementById("paso-paquetes");
      if (banner) banner.scrollIntoView({ behavior: "smooth", block: "start" });
    }
  }

  // ==========================================================================
  // SELECCION DE PAQUETE Y BARRA STICKY
  // ==========================================================================
  function selectPackage(packageId) {
    const game = getActiveGame();
    if (!game) return;

    if (state.selectedPackageId === packageId) {
      state.selectedPackageId = null;
    } else if (game.packages.some((p) => p.id === packageId)) {
      state.selectedPackageId = packageId;
    } else {
      state.selectedPackageId = null;
    }

    renderPackages(game);
    updateStickyBar();

    const pkg = getSelectedPackage();
    if (pkg) {
      showToast(`${game.short_name}: ${pkg.label} ($${formatMiles(pkg.price_cop)} COP)`, "success");
    }
  }

  function updateStepProgress() {
    const game = getActiveGame();
    if (!game) return;
    const hasPkg = Boolean(getSelectedPackage());
    const deliveryCheck = validateDelivery(game, { showErrors: false });

    if (dom.stepBadge1) {
      dom.stepBadge1.textContent = hasPkg ? "Paso 1 ✓" : "Paso 1";
      dom.stepBadge1.classList.toggle("is-done", hasPkg);
    }
    if (dom.step1Packages) {
      dom.step1Packages.classList.toggle("is-step-done", hasPkg);
    }

    if (dom.stepBadge2) {
      dom.stepBadge2.textContent = deliveryCheck.valid ? "Paso 2 ✓" : "Paso 2";
      dom.stepBadge2.classList.toggle("is-done", deliveryCheck.valid);
    }
    if (dom.step2Delivery) {
      dom.step2Delivery.classList.toggle("is-step-done", deliveryCheck.valid);
    }

    if (dom.savedIdChip) {
      const saved = getGameInputs(game.id);
      const hasSaved =
        (game.delivery_type === "direct_uid" && saved.uid.trim().length >= 4) ||
        (game.delivery_type === "direct_uid_zone" &&
          saved.uid.trim().length >= 4 &&
          saved.zone.trim().length >= 2);
      dom.savedIdChip.hidden = !hasSaved;
    }
  }

  function updateStickyBar() {
    const game = getActiveGame();
    const pkg = getSelectedPackage();
    const payment = getActivePayment();

    updateStepProgress();

    if (!pkg || !game) {
      dom.stickyBar.classList.remove("is-visible");
      dom.stickyBar.setAttribute("aria-hidden", "true");
      dom.body.classList.remove("has-sticky-bar");
      return;
    }

    const deliveryCheck = validateDelivery(game, { showErrors: false });

    setSvgUse(dom.stickyCoinIcon, pkg.icon_id || game.currency_icon_id);
    dom.stickyGame.textContent = game.short_name;
    dom.stickyPackage.textContent = pkg.label;
    dom.stickyPrice.textContent = `$${formatMiles(pkg.price_cop)} COP`;
    dom.stickyPayment.textContent = payment.name;

    dom.stickyDeliveryStatus.textContent = `· ${deliveryCheck.summary}`;
    dom.stickyDeliveryStatus.classList.toggle("is-warning", !deliveryCheck.valid);

    dom.stickyBar.classList.add("is-visible");
    dom.stickyBar.setAttribute("aria-hidden", "false");
    dom.body.classList.add("has-sticky-bar");
  }

  // ==========================================================================
  // METODO DE PAGO (PERSISTENTE EN LOCALSTORAGE)
  // ==========================================================================
  function selectPayment(paymentId, { persist = true, notify = false } = {}) {
    if (!paymentsById.has(paymentId)) return;
    state.paymentId = paymentId;

    if (persist) {
      writeStorage(STORAGE_KEY_PAYMENT, paymentId);
    }

    dom.paymentCards.forEach((card) => {
      const selected = card.dataset.paymentId === paymentId;
      card.classList.toggle("is-selected", selected);
      card.setAttribute("aria-checked", String(selected));
    });

    dom.modalPaymentPills.forEach((pill) => {
      const selected = pill.dataset.modalPaymentId === paymentId;
      pill.classList.toggle("is-selected", selected);
      pill.setAttribute("aria-checked", String(selected));
    });

    updateStickyBar();
    if (state.activeModal === "order") {
      updateOrderModalContent();
    }

    if (notify) {
      const payment = getActivePayment();
      showToast(`Método de pago: ${payment.name}`, "info");
    }
  }

  // ==========================================================================
  // WHATSAPP Y MODAL DE CONFIRMACION DE PEDIDO
  // ==========================================================================
  function buildWhatsAppMessage(game, pkg, payment) {
    const saved = getGameInputs(game.id);
    const lines = [
      `¡Hola, ${config.brand_name}! Quiero pedir esta recarga:`,
      "",
      `• Juego: ${game.name}`,
      `• Paquete: ${pkg.label}`,
      `• Total: $${formatMiles(pkg.price_cop)} COP`,
    ];

    if (game.delivery_type === "direct_uid") {
      const label = (game.delivery_fields && game.delivery_fields.uid_label) || "ID de jugador";
      lines.push(`• ${label}: ${saved.uid.trim()}`);
    } else if (game.delivery_type === "direct_uid_zone") {
      lines.push(`• User ID: ${saved.uid.trim()}`);
      lines.push(`• Server ID: ${saved.zone.trim()}`);
    } else {
      lines.push("• Entrega: Código PIN Oficial (Sin contraseñas)");
    }

    lines.push(`• Método de pago: ${payment.name}`);
    lines.push("");
    lines.push("¿Me confirmas disponibilidad y datos para pagar?");

    return lines.join("\n");
  }

  function buildWhatsAppUrl(message) {
    const phone = String(config.whatsapp_number || "573022174416").replace(/\D+/g, "");
    return `https://wa.me/${phone}?text=${encodeURIComponent(message)}`;
  }

  function updateOrderModalContent() {
    const game = getActiveGame();
    const pkg = getSelectedPackage();
    const payment = getActivePayment();
    if (!game || !pkg) return;

    const message = buildWhatsAppMessage(game, pkg, payment);
    const url = buildWhatsAppUrl(message);

    dom.modalPackageSummary.textContent = `${game.short_name} · ${pkg.label} · $${formatMiles(pkg.price_cop)} COP`;
    dom.modalMessagePreview.textContent = message;
    dom.modalWhatsappLink.href = url;
  }

  function openModal(modalType) {
    state.lastFocusedEl = document.activeElement;
    state.activeModal = modalType;
    dom.body.classList.add("modal-open");

    if (modalType === "order") {
      updateOrderModalContent();
      dom.orderModal.hidden = false;
      dom.modalWhatsappLink.focus();
    } else if (modalType === "tutorial") {
      populateTutorialModal(getActiveGame());
      dom.tutorialModal.hidden = false;
      dom.tutorialCloseBtn.focus();
    }
  }

  function clearSimTimers() {
    state.simTimers.forEach((id) => window.clearTimeout(id));
    state.simTimers = [];
    if (dom.simCodeInput) dom.simCodeInput.classList.remove("is-typing");
    if (dom.simRedeemBtn) dom.simRedeemBtn.classList.remove("is-ready", "is-pulsing");
    if (dom.simDemoBtn) dom.simDemoBtn.disabled = false;
  }

  function goToSimStep(step) {
    clearSimTimers();
    state.simStep = step;
    dom.simStepPills.forEach((pill) => {
      const num = Number(pill.dataset.simGoto);
      pill.classList.toggle("is-active", num === step);
      pill.classList.toggle("is-done", num < step);
      pill.setAttribute("aria-selected", String(num === step));
    });
    dom.simScreens.forEach((screen) => {
      const num = Number(screen.dataset.simScreen);
      const visible = num === step;
      screen.hidden = !visible;
      screen.classList.toggle("is-active", visible);
    });
  }

  function runRobloxDemoCode() {
    if (!dom.simCodeInput) return;
    clearSimTimers();
    if (state.simStep !== 2) goToSimStep(2);

    const reduced =
      window.matchMedia &&
      window.matchMedia("(prefers-reduced-motion: reduce)").matches;

    if (dom.simDemoBtn) dom.simDemoBtn.disabled = true;
    dom.simCodeInput.value = "";
    dom.simCodeInput.classList.add("is-typing");

    if (reduced) {
      dom.simCodeInput.value = ROBLOX_DEMO_CODE;
      state.simTimers.push(
        window.setTimeout(() => {
          goToSimStep(3);
          showToast("¡Saldo demo acreditado sin contraseñas!", "success");
        }, 260)
      );
      return;
    }

    const chars = ROBLOX_DEMO_CODE.split("");
    chars.forEach((ch, idx) => {
      state.simTimers.push(
        window.setTimeout(() => {
          dom.simCodeInput.value += ch;
          if (idx === 0 && dom.simRedeemBtn) {
            dom.simRedeemBtn.classList.add("is-ready");
          }
        }, (idx + 1) * 70)
      );
    });

    const doneTyping = chars.length * 70 + 220;
    state.simTimers.push(
      window.setTimeout(() => {
        dom.simCodeInput.classList.remove("is-typing");
        if (dom.simRedeemBtn) dom.simRedeemBtn.classList.add("is-pulsing");
      }, doneTyping)
    );
    state.simTimers.push(
      window.setTimeout(() => {
        goToSimStep(3);
        showToast("¡Saldo demo acreditado sin contraseñas!", "success");
      }, doneTyping + 520)
    );
  }

  function closeActiveModal() {
    if (!state.activeModal) return;

    clearSimTimers();
    dom.orderModal.hidden = true;
    dom.tutorialModal.hidden = true;
    dom.body.classList.remove("modal-open");
    state.activeModal = null;

    if (state.lastFocusedEl && typeof state.lastFocusedEl.focus === "function") {
      state.lastFocusedEl.focus();
    }
    state.lastFocusedEl = null;
  }

  function populateTutorialModal(game) {
    if (!game || !game.pin_tutorial) return;
    const tut = game.pin_tutorial;
    const isRoblox = game.id === "roblox";

    if (dom.tutorialModalKicker) {
      dom.tutorialModalKicker.textContent = isRoblox
        ? "Simulador interactivo oficial · Sin contraseñas"
        : "Guía oficial de canje · Sin contraseñas";
    }
    dom.tutorialModalTitle.textContent = isRoblox
      ? "¿Cómo canjeo mi código de Roblox?"
      : `Cómo canjear tu PIN de ${game.short_name}`;
    dom.tutorialModalSubtitle.textContent = tut.summary || "";

    if (dom.tutorialRobloxSim) dom.tutorialRobloxSim.hidden = !isRoblox;
    if (dom.tutorialGenericView) dom.tutorialGenericView.hidden = isRoblox;
    if (dom.tutorialModalFooter) dom.tutorialModalFooter.hidden = isRoblox;

    if (isRoblox) {
      if (dom.simCodeInput) dom.simCodeInput.value = "";
      goToSimStep(1);
      return;
    }

    dom.tutorialDemoCode.textContent = tut.demo_code || "LOOT-CODE-2026";
    dom.tutorialOfficialLink.href = tut.redeem_url || "#";
    dom.tutorialOfficialLabel.textContent = tut.redeem_url_label || "Abrir página oficial";

    dom.tutorialStepsList.innerHTML = "";
    (tut.steps || []).forEach((step, idx) => {
      const li = document.createElement("li");
      li.className = "tutorial-step-item";
      li.innerHTML = `
        <span class="tutorial-step-num">${idx + 1}</span>
        <div class="tutorial-step-body">
          <strong>${step.title}</strong>
          <p>${step.detail}</p>
        </div>
      `;
      dom.tutorialStepsList.appendChild(li);
    });
  }

  async function copyToClipboard(text) {
    if (navigator.clipboard && typeof navigator.clipboard.writeText === "function") {
      try {
        await navigator.clipboard.writeText(text);
        return true;
      } catch {
        // Fallback manual abajo
      }
    }
    const ta = document.createElement("textarea");
    ta.value = text;
    ta.style.position = "fixed";
    ta.style.opacity = "0";
    document.body.appendChild(ta);
    ta.select();
    let ok = false;
    try {
      ok = document.execCommand("copy");
    } catch {
      ok = false;
    }
    ta.remove();
    return ok;
  }

  // ==========================================================================
  // EVENT LISTENERS
  // ==========================================================================
  function bindEvents() {
    // Selector de juegos
    dom.gameCards.forEach((card) => {
      card.addEventListener("click", () => {
        const gid = card.dataset.gameId;
        if (gid && gid !== state.activeGameId) {
          selectGame(gid, { notify: true, scrollToStore: true });
        } else if (gid) {
          const banner = document.getElementById("paso-paquetes");
          if (banner && window.innerWidth < 900) {
            banner.scrollIntoView({ behavior: "smooth", block: "start" });
          }
        }
      });
    });

    // Buscador de juegos
    if (dom.gameSearch) {
      dom.gameSearch.addEventListener("input", () => {
        const q = normalizeText(dom.gameSearch.value);
        dom.gameSearchClear.hidden = q.length === 0;
        let visibleCount = 0;

        dom.gameCards.forEach((card) => {
          const searchable = normalizeText(card.dataset.gameSearch);
          const show = !q || searchable.includes(q);
          card.hidden = !show;
          if (show) visibleCount += 1;
        });

        dom.gamesEmpty.hidden = visibleCount > 0;
      });
    }

    if (dom.gameSearchClear) {
      dom.gameSearchClear.addEventListener("click", () => {
        dom.gameSearch.value = "";
        dom.gameSearchClear.hidden = true;
        dom.gameCards.forEach((card) => {
          card.hidden = false;
        });
        dom.gamesEmpty.hidden = true;
        dom.gameSearch.focus();
      });
    }

    // Delegacion para tabs de categorias
    dom.categoryTabs.addEventListener("click", (e) => {
      const tab = e.target.closest(".filter-tab[data-filter]");
      if (!tab) return;
      state.activeCategory = tab.dataset.filter || "todos";
      state.packageSearch = "";
      if (dom.packageSearch) dom.packageSearch.value = "";
      if (dom.packageSearchClear) dom.packageSearchClear.hidden = true;

      const game = getActiveGame();
      renderCategoryTabs(game);
      renderPackages(game, { animate: true });
    });

    // Buscador de paquetes
    if (dom.packageSearch) {
      dom.packageSearch.addEventListener("input", () => {
        state.packageSearch = dom.packageSearch.value;
        dom.packageSearchClear.hidden = state.packageSearch.length === 0;
        renderPackages(getActiveGame());
      });
    }

    if (dom.packageSearchClear) {
      dom.packageSearchClear.addEventListener("click", () => {
        state.packageSearch = "";
        dom.packageSearch.value = "";
        dom.packageSearchClear.hidden = true;
        renderPackages(getActiveGame());
        dom.packageSearch.focus();
      });
    }

    if (dom.packagesResetBtn) {
      dom.packagesResetBtn.addEventListener("click", () => {
        const game = getActiveGame();
        state.activeCategory = game.categories.length > 1 ? "todos" : (game.categories[0]?.id || "todos");
        state.packageSearch = "";
        dom.packageSearch.value = "";
        dom.packageSearchClear.hidden = true;
        renderCategoryTabs(game);
        renderPackages(game);
      });
    }

    // Delegacion para seleccion de paquetes y spotlight radial naranja (estilo BuxRush)
    dom.packagesGrid.addEventListener("click", (e) => {
      const card = e.target.closest(".package-card[data-package-id]");
      if (!card) return;
      selectPackage(card.dataset.packageId);
    });

    const supportsFineHover =
      window.matchMedia &&
      window.matchMedia("(hover: hover) and (pointer: fine)").matches;

    if (supportsFineHover) {
      dom.packagesGrid.addEventListener("pointermove", (event) => {
        const card = event.target.closest(".package-card");
        if (!card) return;
        const rect = card.getBoundingClientRect();
        card.style.setProperty("--mx", `${event.clientX - rect.left}px`);
        card.style.setProperty("--my", `${event.clientY - rect.top}px`);
      });

      if (dom.gamesSelector) {
        dom.gamesSelector.addEventListener("pointermove", (event) => {
          const card = event.target.closest(".game-card");
          if (!card) return;
          const rect = card.getBoundingClientRect();
          card.style.setProperty("--mx", `${event.clientX - rect.left}px`);
          card.style.setProperty("--my", `${event.clientY - rect.top}px`);
        });
      }
    }

    // Inputs de entrega (guardados automaticamente en localStorage por juego)
    dom.inputUid.addEventListener("input", () => {
      const saved = getGameInputs(state.activeGameId);
      saved.uid = dom.inputUid.value;
      persistSavedIds();
      dom.inputUid.classList.remove("is-invalid");
      dom.errorUid.hidden = true;
      updateStickyBar();
    });

    dom.inputZoneUid.addEventListener("input", () => {
      const saved = getGameInputs(state.activeGameId);
      saved.uid = dom.inputZoneUid.value;
      persistSavedIds();
      dom.inputZoneUid.classList.remove("is-invalid");
      dom.errorZoneUid.hidden = true;
      updateStickyBar();
    });

    dom.inputZoneServer.addEventListener("input", () => {
      const saved = getGameInputs(state.activeGameId);
      saved.zone = dom.inputZoneServer.value;
      persistSavedIds();
      dom.inputZoneServer.classList.remove("is-invalid");
      dom.errorZoneServer.hidden = true;
      updateStickyBar();
    });

    // Metodos de pago (principal y modal)
    dom.paymentCards.forEach((card) => {
      card.addEventListener("click", () => {
        const pid = card.dataset.paymentId;
        if (pid && pid !== state.paymentId) {
          selectPayment(pid, { notify: true });
        }
      });
    });

    dom.modalPaymentPills.forEach((pill) => {
      pill.addEventListener("click", () => {
        const pid = pill.dataset.modalPaymentId;
        if (pid && pid !== state.paymentId) {
          selectPayment(pid, { notify: true });
        }
      });
    });

    // Sticky bar acciones
    dom.stickyClearBtn.addEventListener("click", () => {
      state.selectedPackageId = null;
      renderPackages(getActiveGame());
      updateStickyBar();
    });

    dom.stickyOrderBtn.addEventListener("click", () => {
      const game = getActiveGame();
      const pkg = getSelectedPackage();
      if (!game || !pkg) return;

      const check = validateDelivery(game, { showErrors: true });
      if (!check.valid) return;

      openModal("order");
    });

    // Botones tutorial PIN + controles del simulador interactivo de Roblox
    [dom.openTutorialBtn, dom.bannerTutorialBtn].forEach((btn) => {
      if (btn) {
        btn.addEventListener("click", () => openModal("tutorial"));
      }
    });

    dom.simStepPills.forEach((pill) => {
      pill.addEventListener("click", () => {
        const num = Number(pill.dataset.simGoto);
        if (num >= 1 && num <= 3) goToSimStep(num);
      });
    });

    if (dom.simNextTo2Btn) {
      dom.simNextTo2Btn.addEventListener("click", () => goToSimStep(2));
    }
    if (dom.simDemoBtn) {
      dom.simDemoBtn.addEventListener("click", runRobloxDemoCode);
    }
    if (dom.simRedeemBtn) {
      dom.simRedeemBtn.addEventListener("click", () => {
        if (dom.simCodeInput && dom.simCodeInput.value.trim().length > 0) {
          goToSimStep(3);
          showToast("¡Saldo demo acreditado sin contraseñas!", "success");
        } else {
          runRobloxDemoCode();
        }
      });
    }
    if (dom.simReplayBtn) {
      dom.simReplayBtn.addEventListener("click", () => {
        if (dom.simCodeInput) dom.simCodeInput.value = "";
        goToSimStep(1);
      });
    }

    // Cerrar modales
    dom.modalCloseBtn.addEventListener("click", closeActiveModal);
    dom.tutorialCloseBtn.addEventListener("click", closeActiveModal);
    dom.tutorialOkBtn.addEventListener("click", closeActiveModal);

    [dom.orderModal, dom.tutorialModal].forEach((backdrop) => {
      backdrop.addEventListener("click", (e) => {
        if (e.target === backdrop) closeActiveModal();
      });
    });

    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && state.activeModal) {
        closeActiveModal();
      }
    });

    // Copiar mensaje en modal de pedido
    dom.modalCopyBtn.addEventListener("click", async () => {
      const text = dom.modalMessagePreview.textContent || "";
      if (!text) return;

      const ok = await copyToClipboard(text);
      if (ok) {
        dom.modalCopyLabel.textContent = "¡Copiado!";
        showToast("Mensaje copiado al portapapeles.", "success");
        window.clearTimeout(state.copyTimer);
        state.copyTimer = window.setTimeout(() => {
          dom.modalCopyLabel.textContent = "Copiar mensaje";
        }, 2000);
      }
    });

    // Acordeon FAQ (cierra los demas al abrir uno, estilo BuxRush)
    dom.faqTriggers.forEach((trigger) => {
      trigger.addEventListener("click", () => {
        const expanded = trigger.getAttribute("aria-expanded") === "true";
        const panelId = trigger.getAttribute("aria-controls");
        const panel = panelId ? document.getElementById(panelId) : null;
        const item = trigger.closest(".faq-item");
        if (!panel) return;

        dom.faqTriggers.forEach((other) => {
          if (other === trigger) return;
          other.setAttribute("aria-expanded", "false");
          const otherId = other.getAttribute("aria-controls");
          const otherPanel = otherId ? document.getElementById(otherId) : null;
          if (otherPanel) otherPanel.hidden = true;
          const otherItem = other.closest(".faq-item");
          if (otherItem) otherItem.classList.remove("is-open");
        });

        trigger.setAttribute("aria-expanded", String(!expanded));
        panel.hidden = expanded;
        if (item) item.classList.toggle("is-open", !expanded);
      });
    });

    // Resaltado activo del navbar segun seccion visible (estilo BuxRush)
    if (dom.navLinks.length && typeof IntersectionObserver !== "undefined") {
      const sections = dom.navLinks
        .map((link) => document.getElementById(link.dataset.navTarget))
        .filter(Boolean);

      if (sections.length) {
        const observer = new IntersectionObserver(
          (entries) => {
            const visible = entries
              .filter((entry) => entry.isIntersecting)
              .sort((a, b) => b.intersectionRatio - a.intersectionRatio);
            if (visible.length > 0) {
              const activeId = visible[0].target.id;
              dom.navLinks.forEach((link) => {
                link.classList.toggle("is-active", link.dataset.navTarget === activeId);
              });
            }
          },
          { rootMargin: "-25% 0px -55% 0px", threshold: [0.1, 0.35, 0.6] }
        );
        sections.forEach((sec) => observer.observe(sec));
      }
    }
  }

  // ==========================================================================
  // FONDO INTERACTIVO ULTRALIVIANO (<canvas> REACTIVO AL CURSOR Y JUEGO ACTIVO)
  // ==========================================================================
  function initBackgroundParticles() {
    const canvas = dom.bgParticles;
    if (!canvas) return;
    if (
      window.matchMedia &&
      window.matchMedia("(prefers-reduced-motion: reduce)").matches
    ) {
      return;
    }

    const ctx = canvas.getContext("2d");
    if (!ctx) return;

    let width = 0;
    let height = 0;
    let particles = [];
    let rafId = null;
    const pointer = { x: -9999, y: -9999, active: false };

    function resize() {
      const dpr = Math.min(window.devicePixelRatio || 1, 1.5);
      width = window.innerWidth;
      height = window.innerHeight;
      canvas.width = Math.floor(width * dpr);
      canvas.height = Math.floor(height * dpr);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);

      const targetCount = width < 768 ? 26 : 64;
      particles = Array.from({ length: targetCount }, () => ({
        x: Math.random() * width,
        y: Math.random() * height,
        vx: (Math.random() - 0.5) * 0.48,
        vy: (Math.random() - 0.5) * 0.48 - 0.12,
        r: Math.random() * 2.1 + 1.4,
        alpha: Math.random() * 0.45 + 0.42,
      }));
    }

    function tick() {
      if (document.hidden) {
        rafId = null;
        return;
      }

      ctx.clearRect(0, 0, width, height);
      const { r, g, b } = state.particleRgb;
      const linkDist = width < 768 ? 110 : 155;

      // Halo interactivo suave que sigue al mouse sobre el fondo
      if (pointer.active) {
        const glow = ctx.createRadialGradient(pointer.x, pointer.y, 0, pointer.x, pointer.y, 190);
        glow.addColorStop(0, `rgba(${r}, ${g}, ${b}, 0.16)`);
        glow.addColorStop(0.55, `rgba(${r}, ${g}, ${b}, 0.05)`);
        glow.addColorStop(1, `rgba(${r}, ${g}, ${b}, 0)`);
        ctx.fillStyle = glow;
        ctx.beginPath();
        ctx.arc(pointer.x, pointer.y, 190, 0, Math.PI * 2);
        ctx.fill();
      }

      for (let i = 0; i < particles.length; i += 1) {
        const p = particles[i];
        p.x += p.vx;
        p.y += p.vy;

        if (p.x < -12) p.x = width + 12;
        if (p.x > width + 12) p.x = -12;
        if (p.y < -12) p.y = height + 12;
        if (p.y > height + 12) p.y = -12;

        // Red luminosa y suave reaccion cerca del cursor en PC
        if (pointer.active) {
          const dx = pointer.x - p.x;
          const dy = pointer.y - p.y;
          const d2 = dx * dx + dy * dy;
          if (d2 < 44100 && d2 > 100) {
            const dist = Math.sqrt(d2);
            const alphaLine = (1 - dist / 210) * 0.58;
            ctx.beginPath();
            ctx.strokeStyle = `rgba(${r}, ${g}, ${b}, ${alphaLine.toFixed(3)})`;
            ctx.lineWidth = 1.2;
            ctx.moveTo(p.x, p.y);
            ctx.lineTo(pointer.x, pointer.y);
            ctx.stroke();
          }
        }

        // Conexiones sutiles entre particulas cercanas
        for (let j = i + 1; j < particles.length; j += 1) {
          const q = particles[j];
          const dx = p.x - q.x;
          const dy = p.y - q.y;
          const d2 = dx * dx + dy * dy;
          if (d2 < linkDist * linkDist) {
            const dist = Math.sqrt(d2);
            const lineAlpha = (1 - dist / linkDist) * 0.24;
            ctx.beginPath();
            ctx.strokeStyle = `rgba(${r}, ${g}, ${b}, ${lineAlpha.toFixed(3)})`;
            ctx.lineWidth = 0.85;
            ctx.moveTo(p.x, p.y);
            ctx.lineTo(q.x, q.y);
            ctx.stroke();
          }
        }

        ctx.beginPath();
        ctx.fillStyle = `rgba(${r}, ${g}, ${b}, ${p.alpha.toFixed(2)})`;
        ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
        ctx.fill();
      }

      rafId = window.requestAnimationFrame(tick);
    }

    window.addEventListener("resize", resize, { passive: true });
    window.addEventListener(
      "pointermove",
      (e) => {
        if (e.pointerType === "mouse") {
          pointer.x = e.clientX;
          pointer.y = e.clientY;
          pointer.active = true;
        }
      },
      { passive: true }
    );
    window.addEventListener("pointerleave", () => {
      pointer.active = false;
    });
    document.addEventListener("visibilitychange", () => {
      if (!document.hidden && !rafId) {
        rafId = window.requestAnimationFrame(tick);
      }
    });

    resize();
    rafId = window.requestAnimationFrame(tick);
  }

  // ==========================================================================
  // INICIALIZACION
  // ==========================================================================
  function init() {
    const savedPayment = readStorage(STORAGE_KEY_PAYMENT);
    const initialPayment =
      savedPayment && paymentsById.has(savedPayment)
        ? savedPayment
        : config.default_payment_id || "nequi";

    selectPayment(initialPayment, { persist: false, notify: false });
    selectGame(state.activeGameId, { notify: false, scrollToStore: false });
    bindEvents();
    initBackgroundParticles();
  }

  init();
})();
