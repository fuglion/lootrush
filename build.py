#!/usr/bin/env python3
"""Compilador estatico y validador de seguridad para LootRush (@LootRush).

Lee `catalog.py` como fuente unica de verdad y genera la salida estatica lista
para GitHub Pages dentro de `docs/`:
  - `docs/index.html` (renderizado con Jinja2 desde `src/template.html`)
  - `docs/catalogo.json` (catalogo publico limpio)
  - `docs/.nojekyll`, `docs/robots.txt`, `docs/sitemap.xml`
  - Suite automatica de `assert` (integridad, tipos de entrega y cero fugas)

Uso:
  python build.py
  python build.py --check-only
"""

from __future__ import annotations

import argparse
import datetime
import json
import sys
from pathlib import Path
from typing import Any

from jinja2 import Environment, FileSystemLoader, select_autoescape

import catalog

# ==============================================================================
# RUTAS DEL PROYECTO
# ==============================================================================
ROOT_DIR: Path = Path(__file__).resolve().parent
SRC_DIR: Path = ROOT_DIR / "src"
DOCS_DIR: Path = ROOT_DIR / "docs"
ASSETS_DIR: Path = DOCS_DIR / "assets"
TEMPLATE_NAME: str = "template.html"

INDEX_HTML_PATH: Path = DOCS_DIR / "index.html"
CATALOGO_JSON_PATH: Path = DOCS_DIR / "catalogo.json"
NOJEKYLL_PATH: Path = DOCS_DIR / ".nojekyll"
ROBOTS_PATH: Path = DOCS_DIR / "robots.txt"
SITEMAP_PATH: Path = DOCS_DIR / "sitemap.xml"

VALID_DELIVERY_TYPES: set[str] = {"direct_uid", "direct_uid_zone", "pin_code"}

DELIVERY_BADGE_LABELS: dict[str, str] = {
    "direct_uid": "Recarga por ID",
    "direct_uid_zone": "ID + Server",
    "pin_code": "Código PIN",
}

PRIVATE_PACKAGE_KEYS: set[str] = {
    "costo_base_cop",
    "costo",
    "margen",
    "ganancia",
    "reparto_50",
    "proveedor",
}


# ==============================================================================
# UTILIDADES DE FORMATO Y SANEAMIENTO PUBLICO
# ==============================================================================
def formato_miles(valor: int | float) -> str:
    """Formatea un entero con punto de miles sin decimales (ej: 17500 -> '17.500')."""
    entero = int(round(valor))
    return f"{entero:,}".replace(",", ".")


def sanitize_package(pkg: dict[str, Any]) -> dict[str, Any]:
    """Exporta UNICAMENTE campos publicos seguros de un paquete."""
    return {
        "id": str(pkg["id"]),
        "label": str(pkg["label"]),
        "amount": str(pkg.get("amount", pkg["label"])),
        "price_cop": int(pkg["price_cop"]),
        "category": str(pkg["category"]),
        "tag": str(pkg.get("tag", "")),
        "icon_id": str(pkg.get("icon_id", "")),
    }


def sanitize_game(game: dict[str, Any]) -> dict[str, Any]:
    """Normaliza un juego para la tienda publica con conteos por categoria."""
    packages = [sanitize_package(p) for p in game["packages"]]
    categories_raw = game.get("categories", [])
    cat_counts: dict[str, int] = {c["id"]: 0 for c in categories_raw}
    for pkg in packages:
        if pkg["category"] in cat_counts:
            cat_counts[pkg["category"]] += 1

    categories = [
        {
            "id": str(c["id"]),
            "label": str(c["label"]),
            "count": cat_counts.get(c["id"], 0),
        }
        for c in categories_raw
    ]

    delivery_type = str(game["delivery_type"])
    sanitized: dict[str, Any] = {
        "id": str(game["id"]),
        "name": str(game["name"]),
        "short_name": str(game.get("short_name", game["name"])),
        "tagline": str(game.get("tagline", "")),
        "badge": str(game.get("badge", "")),
        "theme_color": str(game.get("theme_color", "#00d4ff")),
        "theme_secondary": str(game.get("theme_secondary", "#ffd700")),
        "currency_name": str(game.get("currency_name", "")),
        "currency_short": str(game.get("currency_short", game.get("currency_name", ""))),
        "icon_id": str(game.get("icon_id", "icon-game-default")),
        "cover_image": str(game.get("cover_image", "")),
        "currency_icon_id": str(game.get("currency_icon_id", "icon-curr-coin")),
        "delivery_type": delivery_type,
        "delivery_pill": DELIVERY_BADGE_LABELS.get(delivery_type, "Entrega digital"),
        "delivery_fields": dict(game.get("delivery_fields", {})),
        "pin_tutorial": dict(game.get("pin_tutorial", {})),
        "categories": categories,
        "package_count": len(packages),
        "min_price_cop": min((p["price_cop"] for p in packages), default=0),
        "packages": packages,
    }
    return sanitized


def build_public_payload() -> dict[str, Any]:
    """Construye el objeto completo y seguro de configuracion publica."""
    games = [sanitize_game(g) for g in catalog.GAMES]
    payments = [
        {
            "id": str(m["id"]),
            "name": str(m["name"]),
            "accent": str(m["accent"]),
            "description": str(m["description"]),
            "icon_id": str(m["icon_id"]),
            "default": bool(m.get("default", False)),
        }
        for m in catalog.PAYMENT_METHODS
    ]
    default_payment_id = next(
        (m["id"] for m in payments if m["default"]),
        payments[0]["id"] if payments else "nequi",
    )
    return {
        "brand_name": catalog.BRAND_NAME,
        "brand_handle": catalog.BRAND_HANDLE,
        "site_url": catalog.SITE_URL,
        "modo_demo": catalog.MODO_DEMO,
        "whatsapp_number": catalog.WHATSAPP_NUMBER,
        "whatsapp_display": catalog.WHATSAPP_DISPLAY,
        "default_game_id": catalog.DEFAULT_GAME_ID,
        "default_payment_id": default_payment_id,
        "footer_trm_note": catalog.FOOTER_TRM_NOTE,
        "payment_methods": payments,
        "games": games,
    }


# ==============================================================================
# RESUMEN EN CONSOLA
# ==============================================================================
def print_console_summary(payload: dict[str, Any]) -> None:
    """Imprime un resumen claro del catalogo multijuego compilado."""
    games = payload["games"]
    total_packages = sum(g["package_count"] for g in games)
    sep = "=" * 86
    line = "-" * 86

    print(f"\n{sep}")
    print(f"  {payload['brand_name'].upper()} ({payload['brand_handle']}) · RESUMEN DE COMPILACION PYTHON")
    print(
        f"  WhatsApp: {payload['whatsapp_number']} | Predeterminado: {payload['default_game_id']} | "
        f"Pagos: {', '.join(m['name'] for m in payload['payment_methods'])}"
    )
    print(sep)
    print(
        f"{'#':>2} | {'Juego':<28} | {'Entrega':<16} | {'Paq.':>4} | {'Desde COP':>11} | {'Badge'}"
    )
    print(line)
    for idx, g in enumerate(games, start=1):
        mark = "*" if g["id"] == payload["default_game_id"] else " "
        print(
            f"{idx:>2} | {g['name']:<28} | {g['delivery_type']:<16} | "
            f"{g['package_count']:>4} | ${formato_miles(g['min_price_cop']):>10} | "
            f"{g['badge']}{(' (Default)' if mark == '*' else '')}"
        )
    print(line)
    print(f"TOTALES: {len(games)} juegos activos · {total_packages} paquetes en COP")
    print(sep)


# ==============================================================================
# COMPILACION DE docs/ (LISTO PARA GITHUB PAGES)
# ==============================================================================
def ensure_docs_structure() -> None:
    """Asegura `docs/`, `docs/assets/` y `docs/.nojekyll` sin borrar assets."""
    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    if not NOJEKYLL_PATH.exists():
        NOJEKYLL_PATH.write_text("", encoding="utf-8")


def compile_site(payload: dict[str, Any]) -> None:
    """Compila `src/template.html` en `docs/index.html` y exporta archivos SEO/JSON."""
    ensure_docs_structure()

    env = Environment(
        loader=FileSystemLoader(str(SRC_DIR)),
        autoescape=select_autoescape(enabled_extensions=("html", "xml")),
        trim_blocks=True,
        lstrip_blocks=True,
    )
    env.filters["formato_miles"] = formato_miles
    template = env.get_template(TEMPLATE_NAME)

    default_game = next(
        g for g in payload["games"] if g["id"] == payload["default_game_id"]
    )
    total_packages = sum(g["package_count"] for g in payload["games"])

    # Escapa `</` para evitar cierres accidentales dentro de <script>
    config_json = json.dumps(
        payload, ensure_ascii=False, separators=(",", ":")
    ).replace("</", "<\\/")

    html_output = template.render(
        brand_name=payload["brand_name"],
        brand_handle=payload["brand_handle"],
        site_url=payload["site_url"],
        modo_demo=payload["modo_demo"],
        whatsapp_number=payload["whatsapp_number"],
        whatsapp_display=payload["whatsapp_display"],
        footer_trm_note=payload["footer_trm_note"],
        payment_methods=payload["payment_methods"],
        games=payload["games"],
        default_game=default_game,
        total_games=len(payload["games"]),
        total_packages=total_packages,
        faq_items=catalog.FAQ_ITEMS,
        config_json=config_json,
    )
    INDEX_HTML_PATH.write_text(html_output, encoding="utf-8")

    CATALOGO_JSON_PATH.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    site_url_clean = payload["site_url"].rstrip("/") + "/"
    today_iso = datetime.date.today().isoformat()
    ROBOTS_PATH.write_text(
        f"User-agent: *\nAllow: /\n\nSitemap: {site_url_clean}sitemap.xml\n",
        encoding="utf-8",
    )
    SITEMAP_PATH.write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        "  <url>\n"
        f"    <loc>{site_url_clean}</loc>\n"
        f"    <lastmod>{today_iso}</lastmod>\n"
        "    <changefreq>weekly</changefreq>\n"
        "    <priority>1.0</priority>\n"
        "  </url>\n"
        "</urlset>\n",
        encoding="utf-8",
    )


# ==============================================================================
# SUITE DE VERIFICACION Y ESCANEO DE SEGURIDAD (ASSERTS)
# ==============================================================================
def run_verifications(payload: dict[str, Any], check_only: bool = False) -> int:
    """Valida integridad del catalogo multijuego y escanea `docs/` contra fugas."""
    games = payload["games"]
    payments = payload["payment_methods"]

    # 1. Juego predeterminado y orden principal
    assert len(games) >= 9, f"Se esperaban al menos 9 juegos, hay {len(games)}."
    assert games[0]["id"] == "free-fire", "Free Fire debe ser el primer juego."
    assert payload["default_game_id"] == "free-fire", "El juego predeterminado debe ser free-fire."
    assert games[1]["id"] == "roblox", "Roblox debe ser el segundo juego destacado."

    # 2. Validar 4 metodos de pago exactos y eliminacion de PayPal
    payment_ids = [m["id"] for m in payments]
    assert payment_ids == ["nequi", "bancolombia", "bre-b", "binance"], (
        f"Metodos de pago inesperados: {payment_ids}"
    )
    assert payload["whatsapp_number"] == "573022174416", "WhatsApp oficial incorrecto."

    # 3. Validar cada juego, categorias, delivery_type e IDs unicos
    seen_game_ids: set[str] = set()
    seen_pkg_ids: set[str] = set()

    for g in games:
        gid = g["id"]
        assert gid not in seen_game_ids, f"Juego duplicado: {gid}"
        seen_game_ids.add(gid)

        dtype = g["delivery_type"]
        assert dtype in VALID_DELIVERY_TYPES, f"delivery_type invalido en {gid}: {dtype}"

        if dtype == "direct_uid":
            assert g["delivery_fields"].get("uid_label"), f"Falta uid_label en {gid}"
        elif dtype == "direct_uid_zone":
            assert g["delivery_fields"].get("uid_label"), f"Falta uid_label en {gid}"
            assert g["delivery_fields"].get("zone_label"), f"Falta zone_label en {gid}"
        elif dtype == "pin_code":
            tut = g["pin_tutorial"]
            assert tut.get("badge"), f"Falta pin_tutorial.badge en {gid}"
            assert len(tut.get("steps", [])) >= 3, f"Faltan pasos de tutorial en {gid}"

        cat_ids = {c["id"] for c in g["categories"]}
        assert len(cat_ids) >= 1, f"{gid} debe tener al menos una categoria."
        assert len(g["packages"]) >= 1, f"{gid} debe tener al menos un paquete."

        for pkg in g["packages"]:
            pid = pkg["id"]
            assert pid not in seen_pkg_ids, f"Paquete duplicado: {pid}"
            seen_pkg_ids.add(pid)
            assert pkg["price_cop"] > 0, f"Precio invalido en {pid}"
            assert pkg["category"] in cat_ids, f"Categoria invalida en {pid}: {pkg['category']}"
            assert not (PRIVATE_PACKAGE_KEYS & set(pkg.keys())), (
                f"Claves privadas detectadas en paquete publico {pid}"
            )

    # 4. Conteos exactos aprobados de los 9 juegos base (148 paquetes)
    expected_counts = {
        "free-fire": 12,
        "roblox": 27,
        "mobile-legends": 17,
        "blood-strike": 25,
        "pubg-mobile": 11,
        "marvel-rivals": 14,
        "wild-rift": 11,
        "valorant": 19,
        "league-of-legends": 12,
    }
    by_id = {g["id"]: g for g in games}
    for gid, expected in expected_counts.items():
        actual = by_id[gid]["package_count"]
        assert actual == expected, f"{gid}: se esperaban {expected} paquetes, hay {actual}."

    # Verificar los 3 filtros exactos de Roblox heredados de BuxRush (10/7/10)
    roblox_cats = {c["id"]: c["count"] for c in by_id["roblox"]["categories"]}
    assert roblox_cats == {"basicos": 10, "populares": 7, "pro": 10}, (
        f"Conteos de Roblox inesperados: {roblox_cats}"
    )

    # 5. Escaneo de seguridad sobre todos los archivos de texto en docs/
    prohibited_terms = (
        "paypal",
        "costo_base",
        "margen",
        "ganancia",
        "reparto_50",
    )
    audited_exts = {".html", ".json", ".css", ".js"}
    scanned_files = 0

    if DOCS_DIR.exists():
        for file_path in sorted(DOCS_DIR.rglob("*")):
            if file_path.is_file() and file_path.suffix.lower() in audited_exts:
                content_lower = file_path.read_text(encoding="utf-8").lower()
                for term in prohibited_terms:
                    assert term not in content_lower, (
                        f"TERMINO PROHIBIDO '{term}' detectado en {file_path.relative_to(ROOT_DIR)}"
                    )
                scanned_files += 1

    # 6. Verificar archivos de despliegue
    if not check_only:
        assert INDEX_HTML_PATH.is_file(), "Falta docs/index.html tras compilar."
        assert CATALOGO_JSON_PATH.is_file(), "Falta docs/catalogo.json tras compilar."
        assert NOJEKYLL_PATH.is_file(), "Falta docs/.nojekyll tras compilar."
        assert ASSETS_DIR.is_dir(), "Falta la carpeta docs/assets/."

        json_data = json.loads(CATALOGO_JSON_PATH.read_text(encoding="utf-8"))
        assert json_data["default_game_id"] == "free-fire"
        assert len(json_data["games"]) == len(games)

    return scanned_files


# ==============================================================================
# PUNTO DE ENTRADA CLI
# ==============================================================================
def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Compila la tienda estatica multijuego LootRush y ejecuta auditoria."
    )
    parser.add_argument(
        "--check-only",
        action="store_true",
        help="Valida el catalogo y escanea docs/ sin sobrescribir archivos.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    args = parse_args(argv)
    payload = build_public_payload()
    print_console_summary(payload)

    if args.check_only:
        print("\n[CHECK-ONLY] Auditoria ejecutada sin sobrescribir archivos en docs/.")
    else:
        compile_site(payload)
        print(
            "\n[BUILD] Sitio estatico compilado en docs/:\n"
            f"  - {INDEX_HTML_PATH.relative_to(ROOT_DIR)}\n"
            f"  - {CATALOGO_JSON_PATH.relative_to(ROOT_DIR)}\n"
            f"  - {NOJEKYLL_PATH.relative_to(ROOT_DIR)}\n"
            f"  - {ROBOTS_PATH.relative_to(ROOT_DIR)}\n"
            f"  - {SITEMAP_PATH.relative_to(ROOT_DIR)}"
        )

    scanned = run_verifications(payload, check_only=args.check_only)
    total_pkgs = sum(g["package_count"] for g in payload["games"])
    print(
        f"[OK] Verificacion completa: {len(payload['games'])} juegos, {total_pkgs} paquetes, "
        f"4 metodos de pago (sin PayPal), 0 fugas en {scanned} archivo(s) de docs/."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
