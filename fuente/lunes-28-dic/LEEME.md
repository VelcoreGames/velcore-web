# 5 videos del lunes 28 dic 2026 (Remotion, 1080 × 1920, 30 fps)

`zurdos` (10 am) · `uvas` (12 pm) · `langosta` (2 pm) · `gimnasio` (3 pm) · `bola` (8 pm).

**Todo va amarrado a las palabras:** las escenas usan `q('palabra', n)`; al cambiar la voz se acomodan solas.

1. `npm i`
2. Voz en ElevenLabs ("Javier Velcore", Eleven v4, 35 % / 75 %) → `voz/<id>.mp3`. En el guion se escribe "Velcor".
3. `python3 scripts/voz.py <id> voz/<id>.mp3` → tiempos por palabra.
4. `node scripts/vista.mjs <id> 1.1` → hoja de fotogramas.
5. `node scripts/render.mjs <id> out/<id>-mudo.mp4 1` → video sin audio.
6. `python3 scripts/audio.py <id> voz/<id>.wav` → música, efectos y voz. Unir con ffmpeg (`loudnorm=I=-16:TP=-1.5`).

- `src/piezas.tsx`: hamburguesa, uvas, reloj, ensalada, bola, torre, fuegos, periódico, puerta. `src/kit.tsx` y `src/art.tsx`: base común.
- `scripts/oye.py`: transcribe un audio y lo compara con el guion.

## Fuentes de los datos
- Hamburguesa: Museum of Hoaxes (hoaxes.org), History.
- Uvas: The Diplomat in Spain, Directo al Paladar. El origen de 1909 se cuenta como "cuentan que", porque la costumbre ya existía en Madrid.
- Ensalada: NBC News, The Hollywood Reporter, Today (dic 2026).
- Gimnasio: NPR, Planet Money (episodio 590 y nota del 30 dic 2014).
- Bola: History, Smithsonian, Times Square Alliance.
