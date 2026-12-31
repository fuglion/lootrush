#!/usr/bin/env python3
"""Fuente unica de verdad del catalogo de LootRush (@LootRush).

ARQUITECTURA PLUG & PLAY:
Para agregar un juego nuevo en el futuro (por ejemplo, Call of Duty Mobile):
  1. Anade un diccionario nuevo a la lista `GAMES` siguiendo el mismo formato.
  2. Ejecuta `python build.py`.
  3. Listo: el sitio estatico en `docs/` se actualiza automaticamente sin tocar HTML ni CSS.

Tipos de entrega soportados (`delivery_type`):
  - "direct_uid"      -> Renderiza 1 campo obligatorio (UID / ID de jugador).
  - "direct_uid_zone" -> Renderiza 2 campos obligatorios (User ID + Server ID).
  - "pin_code"        -> Oculta campos de ID, muestra badge de Codigo PIN Oficial
                         y habilita el modal con el tutorial paso a paso de canje.
"""

from __future__ import annotations

from typing import Any

# ==============================================================================
# CONFIGURACION GENERAL DE LA TIENDA
# ==============================================================================
BRAND_NAME: str = "LootRush"
BRAND_HANDLE: str = "@LootRush"
SITE_URL: str = "https://fuglion.github.io/lootrush/"
WHATSAPP_NUMBER: str = "573022174416"
WHATSAPP_DISPLAY: str = "302 217 4416"
DEFAULT_GAME_ID: str = "free-fire"
MODO_DEMO: bool = False
FOOTER_TRM_NOTE: str = (
    "Precios en COP sujetos a actualización según tasa vigente. "
    "Entrega digital verificada para Colombia."
)

# ==============================================================================
# METODOS DE PAGO ACTIVOS EN COLOMBIA (4 MEDIOS — SIN PAYPAL)
# ==============================================================================
PAYMENT_METHODS: list[dict[str, Any]] = [
    {
        "id": "nequi",
        "name": "Nequi",
        "accent": "#da0081",
        "description": "Transferencia al instante",
        "icon_id": "icon-nequi",
        "default": True,
    },
    {
        "id": "bancolombia",
        "name": "Bancolombia",
        "accent": "#fdda24",
        "description": "App o corresponsal",
        "icon_id": "icon-bancolombia",
        "default": False,
    },
    {
        "id": "bre-b",
        "name": "Llave Bre-B",
        "accent": "#00e5a0",
        "description": "Inmediata 24/7",
        "icon_id": "icon-breb",
        "default": False,
    },
    {
        "id": "binance",
        "name": "Binance Pay",
        "accent": "#f3ba2f",
        "description": "USDT sin comisiones",
        "icon_id": "icon-binance",
        "default": False,
    },
]

# ==============================================================================
# CATALOGO OFICIAL APROBADO (9 JUEGOS · 148 PAQUETES EN COP)
# ==============================================================================
GAMES: list[dict[str, Any]] = [
    # --------------------------------------------------------------------------
    # 1. FREE FIRE (Predeterminado al abrir la tienda)
    # --------------------------------------------------------------------------
    {
        "id": "free-fire",
        "name": "Free Fire",
        "short_name": "Free Fire",
        "tagline": "Diamantes directos a tu ID en minutos",
        "badge": "Más vendido",
        "theme_color": "#ff6b1a",
        "theme_secondary": "#ffb020",
        "currency_name": "Diamantes",
        "currency_short": "Diam.",
        "icon_id": "icon-game-freefire",
        "cover_image": "assets/games/free-fire.png",
        "currency_icon_id": "icon-curr-ff-diamond",
        "delivery_type": "direct_uid",
        "delivery_fields": {
            "uid_label": "ID de jugador (Free Fire)",
            "uid_placeholder": "Ej: 1849203847",
            "uid_help": (
                "Abre Free Fire, toca tu perfil en la esquina superior izquierda "
                "y copia el número ID debajo de tu apodo."
            ),
            "uid_inputmode": "numeric",
        },
        "categories": [
            {"id": "diamantes", "label": "Diamantes"},
        ],
        "packages": [
            {"id": "ff-110", "label": "110 Diamantes", "amount": "110", "price_cop": 4500, "category": "diamantes", "tag": ""},
            {"id": "ff-220", "label": "220 Diamantes", "amount": "220", "price_cop": 8800, "category": "diamantes", "tag": ""},
            {"id": "ff-341", "label": "341 Diamantes", "amount": "341", "price_cop": 12600, "category": "diamantes", "tag": ""},
            {"id": "ff-451", "label": "451 Diamantes", "amount": "451", "price_cop": 17000, "category": "diamantes", "tag": ""},
            {"id": "ff-572", "label": "572 Diamantes", "amount": "572", "price_cop": 20600, "category": "diamantes", "tag": ""},
            {"id": "ff-682", "label": "682 Diamantes", "amount": "682", "price_cop": 25000, "category": "diamantes", "tag": ""},
            {"id": "ff-1166", "label": "1.166 Diamantes", "amount": "1.166", "price_cop": 40600, "category": "diamantes", "tag": "Popular"},
            {"id": "ff-1738", "label": "1.738 Diamantes", "amount": "1.738", "price_cop": 61100, "category": "diamantes", "tag": ""},
            {"id": "ff-2398", "label": "2.398 Diamantes", "amount": "2.398", "price_cop": 80600, "category": "diamantes", "tag": ""},
            {"id": "ff-3080", "label": "3.080 Diamantes", "amount": "3.080", "price_cop": 105600, "category": "diamantes", "tag": ""},
            {"id": "ff-6160", "label": "6.160 Diamantes", "amount": "6.160", "price_cop": 191500, "category": "diamantes", "tag": ""},
            {"id": "ff-7667", "label": "7.667 Diamantes", "amount": "7.667", "price_cop": 244600, "category": "diamantes", "tag": ""},
        ],
    },
    # --------------------------------------------------------------------------
    # 2. ROBLOX (Producto estrella — 27 paquetes exactos heredados de BuxRush)
    # --------------------------------------------------------------------------
    {
        "id": "roblox",
        "name": "Roblox",
        "short_name": "Roblox",
        "tagline": "Pines digitales oficiales canjeables en roblox.com/redeem",
        "badge": "Estrella · PIN",
        "theme_color": "#ffd700",
        "theme_secondary": "#00d4ff",
        "currency_name": "Robux",
        "currency_short": "Robux",
        "icon_id": "icon-game-roblox",
        "cover_image": "assets/games/roblox.png",
        "currency_icon_id": "icon-curr-robux",
        "delivery_type": "pin_code",
        "pin_tutorial": {
            "badge": "Entrega por Código PIN Oficial (Sin contraseñas)",
            "summary": (
                "No necesitas compartir tu usuario ni contraseña. Te entregamos un "
                "código PIN oficial que tú mismo canjeas en la web de Roblox."
            ),
            "redeem_url": "https://www.roblox.com/es/redeem",
            "redeem_url_label": "Abrir roblox.com/es/redeem",
            "demo_code": "LOOT-RBLX-2026",
            "steps": [
                {
                    "title": "Entra a la página oficial de Roblox",
                    "detail": (
                        "Abre roblox.com/es/redeem desde tu celular o PC e inicia "
                        "sesión con tu propia cuenta de Roblox."
                    ),
                },
                {
                    "title": "Ingresa el código PIN",
                    "detail": (
                        "Copia el código digital que te enviamos por WhatsApp tras "
                        "confirmar tu pago y pégalo en el campo 'Código'."
                    ),
                },
                {
                    "title": "Toca 'Canjear' y disfruta",
                    "detail": (
                        "Presiona Canjear y tu saldo de Robux se acreditará al instante "
                        "en tu cuenta, 100% seguro."
                    ),
                },
            ],
        },
        "categories": [
            {"id": "basicos", "label": "Básicos (10–400)"},
            {"id": "populares", "label": "Populares (500–1.500)"},
            {"id": "pro", "label": "Pro (1.700–7.500)"},
        ],
        "packages": [
            # Básicos (10–400) — 10 paquetes exactos de BuxRush
            {"id": "r-10", "label": "10 Robux", "amount": "10", "price_cop": 1000, "category": "basicos", "tag": ""},
            {"id": "r-20", "label": "20 Robux", "amount": "20", "price_cop": 1800, "category": "basicos", "tag": ""},
            {"id": "r-30", "label": "30 Robux", "amount": "30", "price_cop": 2500, "category": "basicos", "tag": ""},
            {"id": "r-40", "label": "40 Robux", "amount": "40", "price_cop": 3200, "category": "basicos", "tag": ""},
            {"id": "r-50", "label": "50 Robux", "amount": "50", "price_cop": 3500, "category": "basicos", "tag": ""},
            {"id": "r-100", "label": "100 Robux", "amount": "100", "price_cop": 6000, "category": "basicos", "tag": ""},
            {"id": "r-150", "label": "150 Robux", "amount": "150", "price_cop": 8500, "category": "basicos", "tag": ""},
            {"id": "r-200", "label": "200 Robux", "amount": "200", "price_cop": 11400, "category": "basicos", "tag": ""},
            {"id": "r-300", "label": "300 Robux", "amount": "300", "price_cop": 16900, "category": "basicos", "tag": ""},
            {"id": "r-400", "label": "400 Robux", "amount": "400", "price_cop": 22700, "category": "basicos", "tag": ""},
            # Populares (500–1.500) — 7 paquetes exactos de BuxRush
            {"id": "r-500", "label": "500 Robux", "amount": "500", "price_cop": 27800, "category": "populares", "tag": ""},
            {"id": "r-600", "label": "600 Robux", "amount": "600", "price_cop": 33300, "category": "populares", "tag": ""},
            {"id": "r-800", "label": "800 Robux", "amount": "800", "price_cop": 44400, "category": "populares", "tag": ""},
            {"id": "r-1000", "label": "1.000 Robux", "amount": "1.000", "price_cop": 54900, "category": "populares", "tag": "Más vendido"},
            {"id": "r-1200", "label": "1.200 Robux", "amount": "1.200", "price_cop": 56100, "category": "populares", "tag": ""},
            {"id": "r-1300", "label": "1.300 Robux", "amount": "1.300", "price_cop": 60800, "category": "populares", "tag": ""},
            {"id": "r-1500", "label": "1.500 Robux", "amount": "1.500", "price_cop": 70000, "category": "populares", "tag": ""},
            # Pro (1.700–7.500) — 10 paquetes exactos de BuxRush
            {"id": "r-1700", "label": "1.700 Robux", "amount": "1.700", "price_cop": 87400, "category": "pro", "tag": ""},
            {"id": "r-2000", "label": "2.000 Robux", "amount": "2.000", "price_cop": 102600, "category": "pro", "tag": ""},
            {"id": "r-2500", "label": "2.500 Robux", "amount": "2.500", "price_cop": 128300, "category": "pro", "tag": ""},
            {"id": "r-2800", "label": "2.800 Robux", "amount": "2.800", "price_cop": 143800, "category": "pro", "tag": ""},
            {"id": "r-3000", "label": "3.000 Robux", "amount": "3.000", "price_cop": 153900, "category": "pro", "tag": ""},
            {"id": "r-3500", "label": "3.500 Robux", "amount": "3.500", "price_cop": 144600, "category": "pro", "tag": ""},
            {"id": "r-4000", "label": "4.000 Robux", "amount": "4.000", "price_cop": 165200, "category": "pro", "tag": ""},
            {"id": "r-4500", "label": "4.500 Robux", "amount": "4.500", "price_cop": 228800, "category": "pro", "tag": ""},
            {"id": "r-5000", "label": "5.000 Robux", "amount": "5.000", "price_cop": 254200, "category": "pro", "tag": ""},
            {"id": "r-7500", "label": "7.500 Robux", "amount": "7.500", "price_cop": 381300, "category": "pro", "tag": ""},
        ],
    },
    # --------------------------------------------------------------------------
    # 3. MOBILE LEGENDS: BANG BANG
    # --------------------------------------------------------------------------
    {
        "id": "mobile-legends",
        "name": "Mobile Legends: Bang Bang",
        "short_name": "Mobile Legends",
        "tagline": "Diamantes, pases semanales y combos con User ID + Server ID",
        "badge": "Top Rentable",
        "theme_color": "#38bdf8",
        "theme_secondary": "#818cf8",
        "currency_name": "Diamantes",
        "currency_short": "Diam.",
        "icon_id": "icon-game-mlbb",
        "cover_image": "assets/games/mobile-legends.png",
        "currency_icon_id": "icon-curr-mlbb-diamond",
        "delivery_type": "direct_uid_zone",
        "delivery_fields": {
            "uid_label": "User ID",
            "uid_placeholder": "Ej: 123456789",
            "zone_label": "Server ID (Zone)",
            "zone_placeholder": "Ej: 5234",
            "uid_help": (
                "En Mobile Legends toca tu avatar (arriba a la izquierda). Verás tu "
                "ID así: 123456789 (5234). El primer número es tu User ID y el que está "
                "entre paréntesis es tu Server ID."
            ),
            "uid_inputmode": "numeric",
        },
        "categories": [
            {"id": "diamantes", "label": "Diamantes"},
            {"id": "pases-combos", "label": "Pases y Combos"},
        ],
        "packages": [
            # Diamantes (12)
            {"id": "ml-23", "label": "23 Diamantes", "amount": "23", "price_cop": 1900, "category": "diamantes", "tag": ""},
            {"id": "ml-47", "label": "47 Diamantes", "amount": "47", "price_cop": 3700, "category": "diamantes", "tag": ""},
            {"id": "ml-86", "label": "86 Diamantes", "amount": "86", "price_cop": 6500, "category": "diamantes", "tag": ""},
            {"id": "ml-172", "label": "172 Diamantes", "amount": "172", "price_cop": 12800, "category": "diamantes", "tag": ""},
            {"id": "ml-257", "label": "257 Diamantes", "amount": "257", "price_cop": 19500, "category": "diamantes", "tag": "Popular"},
            {"id": "ml-343", "label": "343 Diamantes", "amount": "343", "price_cop": 26000, "category": "diamantes", "tag": ""},
            {"id": "ml-706", "label": "706 Diamantes", "amount": "706", "price_cop": 53200, "category": "diamantes", "tag": ""},
            {"id": "ml-1498", "label": "1.498 Diamantes", "amount": "1.498", "price_cop": 112700, "category": "diamantes", "tag": ""},
            {"id": "ml-2195", "label": "2.195 Diamantes", "amount": "2.195", "price_cop": 163000, "category": "diamantes", "tag": ""},
            {"id": "ml-3688", "label": "3.688 Diamantes", "amount": "3.688", "price_cop": 273300, "category": "diamantes", "tag": ""},
            {"id": "ml-5532", "label": "5.532 Diamantes", "amount": "5.532", "price_cop": 410100, "category": "diamantes", "tag": ""},
            {"id": "ml-9288", "label": "9.288 Diamantes", "amount": "9.288", "price_cop": 686900, "category": "diamantes", "tag": ""},
            # Pases y Combos (5)
            {"id": "ml-semanal-elite", "label": "Paquete Semanal Élite", "amount": "Semanal Élite", "price_cop": 3800, "category": "pases-combos", "tag": "", "icon_id": "icon-item-mlbb-pass"},
            {"id": "ml-pase-semanal", "label": "Pase Semanal 7 días", "amount": "Pase 7 días", "price_cop": 7900, "category": "pases-combos", "tag": "Popular", "icon_id": "icon-item-mlbb-pass"},
            {"id": "ml-mensual-epico", "label": "Paquete Mensual Épico", "amount": "Mensual Épico", "price_cop": 19200, "category": "pases-combos", "tag": "", "icon_id": "icon-item-mlbb-pass"},
            {"id": "ml-combo-172", "label": "Combo 172 Diam. + Pase Semanal", "amount": "172 + Pase", "price_cop": 20400, "category": "pases-combos", "tag": "Combo", "icon_id": "icon-item-mlbb-combo"},
            {"id": "ml-combo-257", "label": "Combo 257 Diam. + Pase Semanal", "amount": "257 + Pase", "price_cop": 27000, "category": "pases-combos", "tag": "Combo", "icon_id": "icon-item-mlbb-combo"},
        ],
    },
    # --------------------------------------------------------------------------
    # 4. BLOOD STRIKE
    # --------------------------------------------------------------------------
    {
        "id": "blood-strike",
        "name": "Blood Strike",
        "short_name": "Blood Strike",
        "tagline": "Oro, Pases de Batalla y Cofres fijos directo a tu ID",
        "badge": "Recarga Directa",
        "theme_color": "#ef4444",
        "theme_secondary": "#f97316",
        "currency_name": "Oro",
        "currency_short": "Oro",
        "icon_id": "icon-game-bloodstrike",
        "cover_image": "assets/games/blood-strike.png",
        "currency_icon_id": "icon-curr-bs-gold",
        "delivery_type": "direct_uid",
        "delivery_fields": {
            "uid_label": "ID de jugador (Blood Strike)",
            "uid_placeholder": "Ej: 4928173645",
            "uid_help": (
                "Abre Blood Strike, entra a tu perfil en la esquina superior izquierda "
                "y copia tu ID numérico de usuario."
            ),
            "uid_inputmode": "numeric",
        },
        "categories": [
            {"id": "oro", "label": "Oro"},
            {"id": "pases-cofres", "label": "Pases y Cofres"},
        ],
        "packages": [
            # Oro (20)
            {"id": "bs-56", "label": "56 Oro", "amount": "56", "price_cop": 1900, "category": "oro", "tag": ""},
            {"id": "bs-105", "label": "105 Oro", "amount": "105", "price_cop": 3400, "category": "oro", "tag": ""},
            {"id": "bs-116", "label": "116 Oro", "amount": "116", "price_cop": 3800, "category": "oro", "tag": ""},
            {"id": "bs-320", "label": "320 Oro", "amount": "320", "price_cop": 10400, "category": "oro", "tag": ""},
            {"id": "bs-352", "label": "352 Oro", "amount": "352", "price_cop": 11500, "category": "oro", "tag": ""},
            {"id": "bs-540", "label": "540 Oro", "amount": "540", "price_cop": 17400, "category": "oro", "tag": ""},
            {"id": "bs-594", "label": "594 Oro", "amount": "594", "price_cop": 19200, "category": "oro", "tag": ""},
            {"id": "bs-645", "label": "645 Oro", "amount": "645", "price_cop": 20900, "category": "oro", "tag": ""},
            {"id": "bs-1100", "label": "1.100 Oro", "amount": "1.100", "price_cop": 34900, "category": "oro", "tag": "Popular"},
            {"id": "bs-1205", "label": "1.205 Oro", "amount": "1.205", "price_cop": 38300, "category": "oro", "tag": ""},
            {"id": "bs-1210", "label": "1.210 Oro", "amount": "1.210", "price_cop": 38400, "category": "oro", "tag": ""},
            {"id": "bs-2260", "label": "2.260 Oro", "amount": "2.260", "price_cop": 69800, "category": "oro", "tag": ""},
            {"id": "bs-2486", "label": "2.486 Oro", "amount": "2.486", "price_cop": 76800, "category": "oro", "tag": ""},
            {"id": "bs-2580", "label": "2.580 Oro", "amount": "2.580", "price_cop": 80000, "category": "oro", "tag": ""},
            {"id": "bs-3120", "label": "3.120 Oro", "amount": "3.120", "price_cop": 97000, "category": "oro", "tag": ""},
            {"id": "bs-5060", "label": "5.060 Oro", "amount": "5.060", "price_cop": 154500, "category": "oro", "tag": ""},
            {"id": "bs-5800", "label": "5.800 Oro", "amount": "5.800", "price_cop": 174700, "category": "oro", "tag": ""},
            {"id": "bs-6380", "label": "6.380 Oro", "amount": "6.380", "price_cop": 192200, "category": "oro", "tag": ""},
            {"id": "bs-10320", "label": "10.320 Oro", "amount": "10.320", "price_cop": 312400, "category": "oro", "tag": ""},
            {"id": "bs-11600", "label": "11.600 Oro", "amount": "11.600", "price_cop": 349400, "category": "oro", "tag": ""},
            # Pases y Cofres Fijos (5)
            {"id": "bs-lucky-chest", "label": "Ultra Skin Lucky Chest", "amount": "Lucky Chest", "price_cop": 1900, "category": "pases-cofres", "tag": "", "icon_id": "icon-item-bs-chest"},
            {"id": "bs-boveda-eterna", "label": "Bóveda Eterna de Revoloteo", "amount": "Bóveda Eterna", "price_cop": 4000, "category": "pases-cofres", "tag": "", "icon_id": "icon-item-bs-chest"},
            {"id": "bs-level-up", "label": "Level Up Pass", "amount": "Level Up Pass", "price_cop": 7500, "category": "pases-cofres", "tag": "", "icon_id": "icon-item-bs-pass"},
            {"id": "bs-pase-elite", "label": "Pase de Batalla Elite 520 Oro", "amount": "Pase Elite", "price_cop": 15000, "category": "pases-cofres", "tag": "Popular", "icon_id": "icon-item-bs-pass"},
            {"id": "bs-pase-premium", "label": "Pase de Batalla Premium", "amount": "Pase Premium", "price_cop": 33400, "category": "pases-cofres", "tag": "", "icon_id": "icon-item-bs-pass"},
        ],
    },
    # --------------------------------------------------------------------------
    # 5. PUBG MOBILE
    # --------------------------------------------------------------------------
    {
        "id": "pubg-mobile",
        "name": "PUBG Mobile",
        "short_name": "PUBG Mobile",
        "tagline": "Unknown Cash (UC) y Elite Pass al instante con tu ID",
        "badge": "Recarga Directa",
        "theme_color": "#eab308",
        "theme_secondary": "#f59e0b",
        "currency_name": "UC",
        "currency_short": "UC",
        "icon_id": "icon-game-pubg",
        "cover_image": "assets/games/pubg-mobile.png",
        "currency_icon_id": "icon-curr-uc",
        "delivery_type": "direct_uid",
        "delivery_fields": {
            "uid_label": "ID de jugador (PUBG Mobile)",
            "uid_placeholder": "Ej: 5192837465",
            "uid_help": (
                "Toca tu foto de perfil en la esquina superior izquierda del lobby "
                "y copia el número ID que aparece junto a tu nombre."
            ),
            "uid_inputmode": "numeric",
        },
        "categories": [
            {"id": "uc", "label": "UC"},
            {"id": "elite-pass", "label": "Elite Pass"},
        ],
        "packages": [
            # UC (8)
            {"id": "pubg-60", "label": "60 UC", "amount": "60", "price_cop": 3700, "category": "uc", "tag": ""},
            {"id": "pubg-300", "label": "300 UC", "amount": "300", "price_cop": 18100, "category": "uc", "tag": ""},
            {"id": "pubg-325", "label": "325 UC", "amount": "325", "price_cop": 18700, "category": "uc", "tag": ""},
            {"id": "pubg-385", "label": "385 UC", "amount": "385", "price_cop": 22400, "category": "uc", "tag": ""},
            {"id": "pubg-660", "label": "660 UC", "amount": "660", "price_cop": 37400, "category": "uc", "tag": "Popular"},
            {"id": "pubg-1800", "label": "1.800 UC", "amount": "1.800", "price_cop": 93400, "category": "uc", "tag": ""},
            {"id": "pubg-3850", "label": "3.850 UC", "amount": "3.850", "price_cop": 186900, "category": "uc", "tag": ""},
            {"id": "pubg-8100", "label": "8.100 UC", "amount": "8.100", "price_cop": 373800, "category": "uc", "tag": ""},
            # Elite Pass (3)
            {"id": "pubg-ep-50", "label": "Elite Pass Lv. 1-50 (360 UC)", "amount": "Elite Lv. 1-50", "price_cop": 22300, "category": "elite-pass", "tag": "", "icon_id": "icon-item-pubg-pass"},
            {"id": "pubg-ep-100", "label": "Elite Pass Lv. 1-100 (720 UC)", "amount": "Elite Lv. 1-100", "price_cop": 41100, "category": "elite-pass", "tag": "Popular", "icon_id": "icon-item-pubg-pass"},
            {"id": "pubg-ep-plus", "label": "Elite Pass Plus Lv. 1-100 (1.920 UC)", "amount": "Elite Plus", "price_cop": 100900, "category": "elite-pass", "tag": "", "icon_id": "icon-item-pubg-pass"},
        ],
    },
    # --------------------------------------------------------------------------
    # 6. MARVEL RIVALS
    # --------------------------------------------------------------------------
    {
        "id": "marvel-rivals",
        "name": "Marvel Rivals",
        "short_name": "Marvel Rivals",
        "tagline": "Celosía (Lattices) y Pases de Lujo directo a tu ID",
        "badge": "Nuevo Hit",
        "theme_color": "#a855f7",
        "theme_secondary": "#ec4899",
        "currency_name": "Celosía",
        "currency_short": "Celosía",
        "icon_id": "icon-game-marvel",
        "cover_image": "assets/games/marvel-rivals.png",
        "currency_icon_id": "icon-curr-lattice",
        "delivery_type": "direct_uid",
        "delivery_fields": {
            "uid_label": "ID de jugador (Marvel Rivals)",
            "uid_placeholder": "Ej: 1094827563",
            "uid_help": (
                "Abre Marvel Rivals, entra a tu perfil en la esquina superior derecha "
                "y copia tu número de ID visible debajo de tu nombre."
            ),
            "uid_inputmode": "numeric",
        },
        "categories": [
            {"id": "celosia", "label": "Celosía (Lattices)"},
            {"id": "pases", "label": "Pases"},
        ],
        "packages": [
            # Celosía (12)
            {"id": "mr-105", "label": "105 Celosía", "amount": "105", "price_cop": 3800, "category": "celosia", "tag": ""},
            {"id": "mr-525", "label": "525 Celosía", "amount": "525", "price_cop": 18400, "category": "celosia", "tag": ""},
            {"id": "mr-1050", "label": "1.050 Celosía", "amount": "1.050", "price_cop": 36700, "category": "celosia", "tag": "Popular"},
            {"id": "mr-1680", "label": "1.680 Celosía", "amount": "1.680", "price_cop": 58600, "category": "celosia", "tag": ""},
            {"id": "mr-1995", "label": "1.995 Celosía", "amount": "1.995", "price_cop": 69500, "category": "celosia", "tag": ""},
            {"id": "mr-2289", "label": "2.289 Celosía", "amount": "2.289", "price_cop": 73300, "category": "celosia", "tag": ""},
            {"id": "mr-2394", "label": "2.394 Celosía", "amount": "2.394", "price_cop": 77000, "category": "celosia", "tag": ""},
            {"id": "mr-2604", "label": "2.604 Celosía", "amount": "2.604", "price_cop": 84300, "category": "celosia", "tag": ""},
            {"id": "mr-3024", "label": "3.024 Celosía", "amount": "3.024", "price_cop": 98800, "category": "celosia", "tag": ""},
            {"id": "mr-3339", "label": "3.339 Celosía", "amount": "3.339", "price_cop": 110000, "category": "celosia", "tag": ""},
            {"id": "mr-5964", "label": "5.964 Celosía", "amount": "5.964", "price_cop": 183200, "category": "celosia", "tag": ""},
            {"id": "mr-12264", "label": "12.264 Celosía", "amount": "12.264", "price_cop": 366200, "category": "celosia", "tag": ""},
            # Pases (2)
            {"id": "mr-pase-lujo", "label": "Pase de Lujo", "amount": "Pase de Lujo", "price_cop": 38300, "category": "pases", "tag": "Popular", "icon_id": "icon-item-mr-pass"},
            {"id": "mr-pase-lujo-bono", "label": "Pase de Lujo + Bono Extra", "amount": "Lujo + Bono", "price_cop": 76700, "category": "pases", "tag": "", "icon_id": "icon-item-mr-pass"},
        ],
    },
    # --------------------------------------------------------------------------
    # 7. WILD RIFT (Riot PIN)
    # --------------------------------------------------------------------------
    {
        "id": "wild-rift",
        "name": "League of Legends: Wild Rift",
        "short_name": "Wild Rift",
        "tagline": "Wild Cores con código PIN oficial de Riot Games",
        "badge": "Riot Oficial",
        "theme_color": "#06b6d4",
        "theme_secondary": "#3b82f6",
        "currency_name": "Wild Cores",
        "currency_short": "WC",
        "icon_id": "icon-game-wildrift",
        "cover_image": "assets/games/wild-rift.png",
        "currency_icon_id": "icon-curr-wc",
        "delivery_type": "pin_code",
        "pin_tutorial": {
            "badge": "Entrega por Código PIN Oficial (Sin contraseñas)",
            "summary": (
                "Recibes un código oficial de Riot Games por WhatsApp y lo canjeas "
                "directamente en el portal oficial de Riot para Wild Rift."
            ),
            "redeem_url": "https://shop.riotgames.com/es-mx/redeem/",
            "redeem_url_label": "Abrir portal oficial de Riot",
            "demo_code": "RIOT-WRFT-2026",
            "steps": [
                {
                    "title": "Abre el portal oficial de canje de Riot",
                    "detail": (
                        "Ingresa a shop.riotgames.com/es-mx/redeem e inicia sesión con "
                        "tu cuenta de Riot Games vinculada a Wild Rift."
                    ),
                },
                {
                    "title": "Pega tu código PIN",
                    "detail": (
                        "Introduce el código digital que te entregamos por WhatsApp "
                        "exactamente como aparece, sin espacios extra."
                    ),
                },
                {
                    "title": "Confirma y recibe tus Wild Cores",
                    "detail": (
                        "Haz clic en Canjear código. Al abrir Wild Rift verás tus Wild "
                        "Cores listos en tu cuenta."
                    ),
                },
            ],
        },
        "categories": [
            {"id": "wild-cores", "label": "Wild Cores"},
        ],
        "packages": [
            {"id": "wr-415", "label": "415 Wild Cores", "amount": "415", "price_cop": 17500, "category": "wild-cores", "tag": ""},
            {"id": "wr-1000", "label": "1.000 Wild Cores", "amount": "1.000", "price_cop": 39500, "category": "wild-cores", "tag": "Popular"},
            {"id": "wr-1415", "label": "1.415 Wild Cores", "amount": "1.415", "price_cop": 56500, "category": "wild-cores", "tag": ""},
            {"id": "wr-1795", "label": "1.795 Wild Cores", "amount": "1.795", "price_cop": 68500, "category": "wild-cores", "tag": ""},
            {"id": "wr-2000", "label": "2.000 Wild Cores", "amount": "2.000", "price_cop": 78500, "category": "wild-cores", "tag": ""},
            {"id": "wr-3000", "label": "3.000 Wild Cores", "amount": "3.000", "price_cop": 117500, "category": "wild-cores", "tag": ""},
            {"id": "wr-3635", "label": "3.635 Wild Cores", "amount": "3.635", "price_cop": 136000, "category": "wild-cores", "tag": ""},
            {"id": "wr-4635", "label": "4.635 Wild Cores", "amount": "4.635", "price_cop": 175000, "category": "wild-cores", "tag": ""},
            {"id": "wr-5630", "label": "5.630 Wild Cores", "amount": "5.630", "price_cop": 204000, "category": "wild-cores", "tag": ""},
            {"id": "wr-6045", "label": "6.045 Wild Cores", "amount": "6.045", "price_cop": 221000, "category": "wild-cores", "tag": ""},
            {"id": "wr-7965", "label": "7.965 Wild Cores", "amount": "7.965", "price_cop": 283000, "category": "wild-cores", "tag": ""},
        ],
    },
    # --------------------------------------------------------------------------
    # 8. VALORANT (Riot PIN)
    # --------------------------------------------------------------------------
    {
        "id": "valorant",
        "name": "Valorant",
        "short_name": "Valorant",
        "tagline": "Valorant Points (VP) con código PIN oficial sin tarjeta",
        "badge": "Riot Oficial",
        "theme_color": "#ff4655",
        "theme_secondary": "#fb7185",
        "currency_name": "VP",
        "currency_short": "VP",
        "icon_id": "icon-game-valorant",
        "cover_image": "assets/games/valorant.png",
        "currency_icon_id": "icon-curr-vp",
        "delivery_type": "pin_code",
        "pin_tutorial": {
            "badge": "Entrega por Código PIN Oficial (Sin contraseñas)",
            "summary": (
                "Te enviamos un código oficial de Valorant Points que canjeas "
                "directamente dentro del cliente de Valorant."
            ),
            "redeem_url": "https://shop.riotgames.com/es-mx/redeem/",
            "redeem_url_label": "Portal web de canje Riot",
            "demo_code": "RIOT-VALO-2026",
            "steps": [
                {
                    "title": "Abre la tienda dentro de Valorant",
                    "detail": (
                        "Inicia sesión en el cliente de Valorant y haz clic en el ícono "
                        "de Valorant Points (VP) en la esquina superior derecha."
                    ),
                },
                {
                    "title": "Elige 'Tarjetas prepagas y códigos'",
                    "detail": (
                        "En los métodos de recarga selecciona la opción 'Tarjetas "
                        "prepagas y códigos' (Prepaid Cards & Codes)."
                    ),
                },
                {
                    "title": "Ingresa el PIN y confirma",
                    "detail": (
                        "Pega el código oficial que recibiste por WhatsApp, haz clic en "
                        "Enviar y tus VP se sumarán al instante."
                    ),
                },
            ],
        },
        "categories": [
            {"id": "vp", "label": "Valorant Points (VP)"},
        ],
        "packages": [
            {"id": "val-460", "label": "460 VP", "amount": "460", "price_cop": 17500, "category": "vp", "tag": ""},
            {"id": "val-920", "label": "920 VP", "amount": "920", "price_cop": 34500, "category": "vp", "tag": ""},
            {"id": "val-1100", "label": "1.100 VP", "amount": "1.100", "price_cop": 39500, "category": "vp", "tag": ""},
            {"id": "val-1380", "label": "1.380 VP", "amount": "1.380", "price_cop": 51500, "category": "vp", "tag": ""},
            {"id": "val-1560", "label": "1.560 VP", "amount": "1.560", "price_cop": 56500, "category": "vp", "tag": ""},
            {"id": "val-2050", "label": "2.050 VP", "amount": "2.050", "price_cop": 68500, "category": "vp", "tag": "Popular"},
            {"id": "val-2200", "label": "2.200 VP", "amount": "2.200", "price_cop": 78500, "category": "vp", "tag": ""},
            {"id": "val-2510", "label": "2.510 VP", "amount": "2.510", "price_cop": 85500, "category": "vp", "tag": ""},
            {"id": "val-2660", "label": "2.660 VP", "amount": "2.660", "price_cop": 95500, "category": "vp", "tag": ""},
            {"id": "val-3150", "label": "3.150 VP", "amount": "3.150", "price_cop": 107500, "category": "vp", "tag": ""},
            {"id": "val-4575", "label": "4.575 VP", "amount": "4.575", "price_cop": 136000, "category": "vp", "tag": ""},
            {"id": "val-5495", "label": "5.495 VP", "amount": "5.495", "price_cop": 170000, "category": "vp", "tag": ""},
            {"id": "val-7125", "label": "7.125 VP", "amount": "7.125", "price_cop": 204000, "category": "vp", "tag": ""},
            {"id": "val-9175", "label": "9.175 VP", "amount": "9.175", "price_cop": 271500, "category": "vp", "tag": ""},
            {"id": "val-9325", "label": "9.325 VP", "amount": "9.325", "price_cop": 282000, "category": "vp", "tag": ""},
            {"id": "val-10040", "label": "10.040 VP", "amount": "10.040", "price_cop": 283000, "category": "vp", "tag": "Mejor valor"},
            {"id": "val-9635", "label": "9.635 VP", "amount": "9.635", "price_cop": 289000, "category": "vp", "tag": ""},
            {"id": "val-10500", "label": "10.500 VP", "amount": "10.500", "price_cop": 300500, "category": "vp", "tag": ""},
            {"id": "val-12800", "label": "12.800 VP", "amount": "12.800", "price_cop": 378000, "category": "vp", "tag": ""},
        ],
    },
    # --------------------------------------------------------------------------
    # 9. LEAGUE OF LEGENDS (Riot PIN)
    # --------------------------------------------------------------------------
    {
        "id": "league-of-legends",
        "name": "League of Legends",
        "short_name": "League of Legends",
        "tagline": "Riot Points (RP) por código PIN oficial pagando en COP",
        "badge": "Riot Oficial",
        "theme_color": "#c89b3c",
        "theme_secondary": "#0ac8b9",
        "currency_name": "RP",
        "currency_short": "RP",
        "icon_id": "icon-game-lol",
        "cover_image": "assets/games/league-of-legends.png",
        "currency_icon_id": "icon-curr-rp",
        "delivery_type": "pin_code",
        "pin_tutorial": {
            "badge": "Entrega por Código PIN Oficial (Sin contraseñas)",
            "summary": (
                "Sin contraseñas ni tarjetas internacionales. Recibes tu código "
                "PIN oficial de RP y lo canjeas tú mismo en el cliente de LoL."
            ),
            "redeem_url": "https://shop.riotgames.com/es-mx/redeem/",
            "redeem_url_label": "Portal web de canje Riot",
            "demo_code": "RIOT-LOLP-2026",
            "steps": [
                {
                    "title": "Entra a la Tienda del cliente de LoL",
                    "detail": (
                        "Abre League of Legends en tu PC y haz clic en el ícono de la "
                        "Tienda (monedas apiladas) en la barra superior."
                    ),
                },
                {
                    "title": "Abre 'Cuenta' → 'Canjear códigos'",
                    "detail": (
                        "Haz clic en el ícono de Cuenta (silueta con engranaje arriba a "
                        "la derecha dentro de la tienda) y entra a 'Canjear códigos'."
                    ),
                },
                {
                    "title": "Pega tu código PIN y listo",
                    "detail": (
                        "Ingresa el código que te enviamos por WhatsApp, presiona Enviar "
                        "y tus RP quedarán acreditados al instante."
                    ),
                },
            ],
        },
        "categories": [
            {"id": "rp", "label": "Riot Points (RP)"},
        ],
        "packages": [
            {"id": "lol-555", "label": "555 RP", "amount": "555", "price_cop": 17500, "category": "rp", "tag": ""},
            {"id": "lol-1100", "label": "1.100 RP", "amount": "1.100", "price_cop": 34500, "category": "rp", "tag": ""},
            {"id": "lol-1330", "label": "1.330 RP", "amount": "1.330", "price_cop": 39500, "category": "rp", "tag": ""},
            {"id": "lol-1655", "label": "1.655 RP", "amount": "1.655", "price_cop": 51500, "category": "rp", "tag": ""},
            {"id": "lol-1885", "label": "1.885 RP", "amount": "1.885", "price_cop": 56500, "category": "rp", "tag": ""},
            {"id": "lol-2365", "label": "2.365 RP", "amount": "2.365", "price_cop": 68500, "category": "rp", "tag": "Popular"},
            {"id": "lol-2920", "label": "2.920 RP", "amount": "2.920", "price_cop": 85500, "category": "rp", "tag": ""},
            {"id": "lol-3475", "label": "3.475 RP", "amount": "3.475", "price_cop": 102500, "category": "rp", "tag": ""},
            {"id": "lol-4805", "label": "4.805 RP", "amount": "4.805", "price_cop": 136000, "category": "rp", "tag": ""},
            {"id": "lol-7405", "label": "7.405 RP", "amount": "7.405", "price_cop": 204000, "category": "rp", "tag": ""},
            {"id": "lol-10775", "label": "10.775 RP", "amount": "10.775", "price_cop": 283000, "category": "rp", "tag": ""},
            {"id": "lol-14470", "label": "14.470 RP", "amount": "14.470", "price_cop": 389000, "category": "rp", "tag": ""},
        ],
    },
]

# ==============================================================================
# PREGUNTAS FRECUENTES (FAQ)
# ==============================================================================
FAQ_ITEMS: list[dict[str, str]] = [
    {
        "id": "faq-seguridad",
        "question": "¿Necesitan mi contraseña para recargar?",
        "answer": (
            "Jamás te pediremos contraseñas, códigos 2FA ni acceso a tus cuentas. "
            "En juegos de recarga directa solo usamos tu ID de jugador (y Server ID en Mobile Legends). "
            "En Roblox, Wild Rift, Valorant y League of Legends te entregamos un código PIN "
            "oficial que tú mismo canjeas en la plataforma del juego."
        ),
    },
    {
        "id": "faq-diferencia",
        "question": "¿Cuál es la diferencia entre recarga directa y código PIN?",
        "answer": (
            "En la recarga directa (Free Fire, Mobile Legends, Blood Strike, PUBG Mobile y "
            "Marvel Rivals) acreditamos el paquete directo a tu ID de jugador en minutos. "
            "En entrega por Código PIN (Roblox, Wild Rift, Valorant y LoL) recibes un código "
            "digital oficial por WhatsApp con su guía paso a paso para canjearlo al instante."
        ),
    },
    {
        "id": "faq-tiempo",
        "question": "¿Cuánto tarda en llegar mi recarga después de pagar?",
        "answer": (
            "En horario de atención procesamos tu pedido en cuestión de minutos una vez "
            "verificamos tu comprobante por WhatsApp. Te confirmamos tan pronto esté "
            "acreditada o te enviamos tu código PIN."
        ),
    },
    {
        "id": "faq-pagos",
        "question": "¿Qué métodos de pago aceptan en Colombia?",
        "answer": (
            "Aceptamos Nequi, Bancolombia, Llave\u00a0Bre\u2011B y Binance\u00a0Pay (USDT). Selecciona tu "
            "medio favorito en la tienda y aparecerá incluido automáticamente en tu pedido "
            "de WhatsApp sin necesitar tarjeta de crédito internacional."
        ),
    },
    {
        "id": "faq-uid-error",
        "question": "¿Qué debo verificar antes de enviar mi pedido?",
        "answer": (
            "En juegos con recarga directa revisa muy bien que tu ID de jugador (y Server ID en Mobile "
            "Legends) no tenga errores antes de confirmar el pago, ya que las recargas digitales "
            "se envían directamente al ID suministrado y no son reversibles."
        ),
    },
]
