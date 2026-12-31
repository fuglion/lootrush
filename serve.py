#!/usr/bin/env python3
"""Servidor local rapido para previsualizar la tienda compilada de LootRush.

Uso:
  python serve.py
  python serve.py --port 8080 --open
"""

from __future__ import annotations

import argparse
import functools
import http.server
import socketserver
import webbrowser
from pathlib import Path

DOCS_DIR: Path = Path(__file__).resolve().parent / "docs"


class ReusableThreadingServer(http.server.ThreadingHTTPServer):
    allow_reuse_address = True
    daemon_threads = True


def main() -> int:
    parser = argparse.ArgumentParser(description="Previsualiza LootRush (carpeta docs/) en local.")
    parser.add_argument("--host", default="127.0.0.1", help="Host local (default: 127.0.0.1)")
    parser.add_argument("--port", type=int, default=8080, help="Puerto local (default: 8080)")
    parser.add_argument(
        "--open",
        action="store_true",
        help="Abre automaticamente la tienda en tu navegador predeterminado.",
    )
    args = parser.parse_args()

    if not (DOCS_DIR / "index.html").is_file():
        print("[AVISO] No se encontro docs/index.html. Ejecuta primero: python build.py")
        return 1

    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(DOCS_DIR))
    url = f"http://{args.host}:{args.port}/"

    with ReusableThreadingServer((args.host, args.port), handler) as httpd:
        print(f"LootRush disponible en: {url}")
        print("Presiona Ctrl+C para detener el servidor.")
        if args.open:
            webbrowser.open(url)
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServidor detenido.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
