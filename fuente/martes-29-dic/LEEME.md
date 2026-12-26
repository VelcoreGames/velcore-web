# 5 videos del martes 29 dic 2026 (Remotion, 1080 × 1920, 30 fps)

`reloj` (relojes de las 10:10) · `aliados` (70 marcas, una película) · `resorte` (el resorte que nadie compraba) · `sabanas` (las sábanas de enero) · `cartera` (la cartera olvidada).

**Todo va amarrado a las palabras:** las escenas usan `q('palabra', n)`; al cambiar la voz se acomodan solas.

1. `npm i`
2. Voz en ElevenLabs ("Javier Velcore", Eleven v4, 35 % / 75 %) → `voz/<id>.mp3`. El guion para la voz está en `textos.py` (se escribe "Velcor").
3. `python3 scripts/oye.py <id> a.mp3 b.mp3` → compara las dos tomas con el guion.
4. `python3 scripts/voz.py <id> voz/<id>.mp3` → tiempos por palabra.
5. `node scripts/vista.mjs <id> 1.4` → hoja de fotogramas.
6. `node scripts/render.mjs <id> out/<id>.mp4` → video sin audio.
7. `python3 scripts/audio.py <id> voz/<id>.wav` → música, efectos y voz.
8. `bash scripts/une.sh <id> <nombre>` → video final.

- `src/piezas2.tsx`: dibujos nuevos (reloj con cara, resorte que camina, taza, cámara, cine, trofeo, tienda, cama, sábanas, cartera, tarjeta, máquina de escribir, libro).

## Fuentes de los datos
- Reloj: Karim y otros, Frontiers in Psychology, 2017 (46 participantes; las 10:10 gustaron más que las 11:30 y las 8:20, y dieron más ganas de comprar que las 11:30).
- Aliados: Deadline, The Disney Scoop, The Numbers (dic 2026). Los 355 millones son el valor en medios de la promoción de las marcas, no lo que gastó el estudio.
- Resorte: PBS American Experience, TIME, Inc.
- Sábanas: PBS (They Made America), HeraldNet, Wikipedia (White sale).
- Cartera: entrevista a Matty Simmons en The Christian Science Monitor / NerdWallet (2017).
