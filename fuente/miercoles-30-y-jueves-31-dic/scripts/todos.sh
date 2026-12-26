while read id n; do [ -n "$1" ] && ! echo " $* " | grep -q " $id " && continue; bash scripts/une.sh $id $n && echo "unido $id"; done <<'L'
llantas la-guia-de-las-llantas
preguntas lo-que-pregunto-google-2026
disco el-logo-de-bola-de-disco
carrito el-carrito-que-nadie-queria
bloques lego-casi-quiebra
mensaje el-primer-mensaje-de-texto
maleta la-maleta-con-ruedas
papelito el-papelito-de-tus-propositos
rendirse el-dia-de-los-que-se-rinden
cuenta la-cuenta-regresiva
L
