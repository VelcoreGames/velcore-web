# 3 videos del domingo 27 dic 2026 (Remotion, 1080 × 1920, 30 fps)

`plastilina` (10 am) · `resumen` (12 pm) · `broma` (8 pm). Guiones y fuentes en `guiones.md`.

**Todo va amarrado a las palabras:** las escenas usan `q('palabra', n)`, así que al cambiar la voz se acomodan solas.

1. `npm i`
2. Voz: generar en ElevenLabs ("Javier Velcore", Eleven v4, 35 % / 75 %) y guardar en `voz/<id>.mp3`.
3. `python3 scripts/voz.py <id> voz/<id>.mp3` → tiempos por palabra (`src/data/<id>.json`).
4. `node scripts/vista.mjs <id> 1.3` → hoja de fotogramas para revisar.
5. `node scripts/render.mjs <id> out/<id>-mudo.mp4` → video sin audio (acepta escala y tramo).
6. `python3 scripts/audio.py <id> voz/<id>.wav` → música, efectos y voz.
7. Unir con ffmpeg.

Sin voz, `python3 scripts/guion.py` pone tiempos estimados.
- `src/kit.tsx`: escena, subtítulos, cierre, teléfono, tarjetas, ventana de Velcore, personajes. `src/art.tsx`: dibujos base.
