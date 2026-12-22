# Posts del 26 al 31 de diciembre de 2026 (semana 4)

Cuadrados (1080 × 1080), fondo blanco, logo a color (V con cohete en degradado azul-morado, "elcore" en #0a1b5e).

- `posts.py`: contenido de los 12 posts (HTML/CSS).
- `base.py`: plantilla común (encabezado, título, pie, piezas).
- `sq.py`: convierte la plantilla al formato cuadrado con fondo blanco.
- `render_sq.py`: los renderiza con Playwright (Chromium) a 1080 × 1080 y los guarda en JPG calidad 92.
- `logo-color.svg`: logo a dos colores, sacado de `media/velcore-logo.svg` del sitio.

Para volver a generarlos: poner `Sora.ttf`, `Roboto.ttf` y `JetBrainsMono.ttf` (Google Fonts) en `fonts/`, ajustar la ruta del logo en `base.py` y correr `python3 render_sq.py`.
