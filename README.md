# 🦊 LootRush — Tienda Multijuego de Recargas Digitales (Colombia)

Tienda estática generada con **Python + Jinja2**, optimizada *Mobile-First* y lista para publicar directamente en **GitHub Pages** desde la carpeta `docs/`.

## Estructura del proyecto

```text
lootrush/
├── catalog.py        # Fuente única de verdad (juegos, paquetes en COP, pagos y FAQ)
├── build.py          # Compila src/template.html -> docs/ y ejecuta auditoría automática
├── serve.py          # Servidor local rápido para previsualizar docs/ en tu navegador
├── requirements.txt  # Dependencia única: Jinja2
├── src/
│   └── template.html # Plantilla Jinja2 100% dinámica
└── docs/             # Salida estática lista para GitHub Pages
    ├── index.html
    ├── catalogo.json
    ├── styles.css
    ├── app.js
    ├── .nojekyll
    ├── robots.txt
    ├── sitemap.xml
    └── assets/
        ├── logo-lootrush.png
        └── favicon.png
```

## Comandos rápidos

1. **Compilar la tienda y correr validaciones:**
   ```bash
   python build.py
   ```
   *(Para auditar sin sobrescribir `docs/`, usa `python build.py --check-only`.)*

2. **Previsualizar localmente en el navegador:**
   ```bash
   python serve.py
   ```
   Luego abre `http://127.0.0.1:8080`.

## Cómo agregar un juego nuevo en menos de 2 minutos (Plug & Play)

Solo edita `catalog.py`, agrega un diccionario nuevo dentro de `GAMES` y ejecuta `python build.py`. No necesitas editar HTML, CSS ni JS.

Ejemplo para agregar **Call of Duty Mobile**:

```python
{
    "id": "cod-mobile",
    "name": "Call of Duty: Mobile",
    "short_name": "COD Mobile",
    "tagline": "CP directos a tu UID al instante",
    "badge": "Recarga Directa",
    "theme_color": "#22c55e",
    "theme_secondary": "#eab308",
    "currency_name": "CP",
    "currency_short": "CP",
    "icon_id": "icon-game-default",
    "currency_icon_id": "icon-curr-coin",
    "delivery_type": "direct_uid",  # "direct_uid" | "direct_uid_zone" | "pin_code"
    "delivery_fields": {
        "uid_label": "UID de Call of Duty Mobile",
        "uid_placeholder": "Ej: 6742819304819204",
        "uid_help": "Abre tu perfil en el juego y copia el número UID.",
        "uid_inputmode": "numeric",
    },
    "categories": [
        {"id": "cp", "label": "CP"},
    ],
    "packages": [
        {"id": "cod-80", "label": "80 CP", "amount": "80", "price_cop": 4500, "category": "cp", "tag": ""},
    ],
}
```

## Publicar en GitHub Pages

1. Sube la carpeta `lootrush/` a un repositorio de GitHub.
2. En el repositorio, ve a **Settings → Pages**.
3. En **Source**, elige **Deploy from a branch**, rama `main` y carpeta `/docs`.
4. Guarda y en ~1 minuto tu tienda estará en línea.
