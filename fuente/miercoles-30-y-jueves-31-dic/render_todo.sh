cd /home/claude/v7
for i in ${@:-llantas preguntas disco carrito bloques mensaje maleta papelito rendirse cuenta}; do node scripts/render.mjs $i out/$i.tmp.mp4 > out/$i.log 2>&1 && mv out/$i.tmp.mp4 out/$i.mp4 && echo "OK $i $(date +%T)" || echo "FALLA $i"; done
