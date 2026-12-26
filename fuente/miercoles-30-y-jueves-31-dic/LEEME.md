# 10 videos del miércoles 30 y jueves 31 dic 2026 (Remotion, 1080 × 1920, 30 fps)

**Miércoles 30:** `llantas` (la guía de las llantas) · `preguntas` (lo que preguntó Google en 2026) · `disco` (el logo de bola de disco) · `carrito` (el carrito que nadie quería) · `bloques` (LEGO casi quiebra).

**Jueves 31:** `mensaje` (el primer mensaje de texto) · `maleta` (la maleta con ruedas) · `papelito` (el papelito de tus propósitos) · `rendirse` (el día de los que se rinden) · `cuenta` (la cuenta regresiva).

**Todo va amarrado a las palabras:** las escenas usan `q('palabra', n)`; al cambiar la voz se acomodan solas.

1. `npm i`
2. Voz en ElevenLabs ("Javier Velcore", Eleven v4) → `voz/<id>.mp3`. El guion para la voz está en `textos.py` (se escribe "Velcor").
3. `python3 scripts/oye.py <id> a.mp3 b.mp3` → compara las dos tomas con el guion.
4. `python3 scripts/voz.py <id> voz/<id>.mp3` → tiempos por palabra.
5. `python3 scripts/cues.py` → revisa que cada escena encuentre su palabra.
6. `node scripts/vista.mjs <id> 1.4` → hoja de fotogramas.
7. `bash render_todo.sh <id>` → video sin audio.
8. `node scripts/eventos.mjs <id>` y `python3 scripts/audio.py <id> voz/<id>.wav` → efectos en el segundo exacto, música y voz.
9. `bash scripts/todos.sh <id>` → video final.

- `src/piezas3.tsx`: dibujos nuevos y atajos. `publicaciones.py`: textos para Metricool.

## Fuentes de los datos
- Llantas: guide.michelin.com (historia de la guía).
- Preguntas: Google, Año en búsquedas México 2026; Search Engine Land.
- Disco: Fast Company México, Marketing Directo.
- Carrito: history.com.
- LEGO: Knowledge at Wharton, Harvard Business School.
- Mensaje: RNZ, exchange4media.
- Maleta: Expansión, TIME.
- Papelito: post-it.com, Twin Cities Business.
- Rendirse: Cycling Weekly (Strava, 31.5 millones de actividades; las fuentes difieren en el día exacto, por eso el guion dice "segunda semana").
- Cuenta: Smithsonian Magazine, TCM.
