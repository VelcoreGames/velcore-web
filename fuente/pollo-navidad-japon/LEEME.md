# Video "En Japón, la cena de Navidad es pollo frito" (dic 2026)

Proyecto de Remotion: 1080 × 1920, 30 fps, 63 s. Sirve de base para los siguientes videos.

- `src/art.tsx`: piezas dibujadas en código (cubeta, personajes con movimiento, calendario, luces, confeti…).
- `src/Video.tsx`: las 13 escenas, amarradas a los segundos de la voz.
- `src/Caption.tsx`: subtítulo palabra por palabra (`*` antes de la palabra = amarillo).
- `src/words.json`: segundo en que se dice cada palabra (sale de `scripts/asr.py` + `scripts/align.py`).
- `scripts/audio.py`: música y efectos originales, y la mezcla con la voz.
- `scripts/stills.mjs`: saca fotogramas de prueba.

La voz no se guarda aquí: se genera en ElevenLabs ("Javier Velcore", Eleven v4, estabilidad 35 %, similitud 75 %).

Render: `npm i` y `npx remotion render src/index.ts Japon out/japon-mudo.mp4 --muted --crf=17`; luego se une el audio con ffmpeg.
