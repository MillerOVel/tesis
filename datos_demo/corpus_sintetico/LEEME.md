# Corpus sintético (solo para desarrollo)

60 consultas **escritas a mano por el autor** sobre el catálogo ficticio `moda-demo`
(12 por tipo: disponibilidad, características, precio, recomendación e imagen). Las consultas
con imagen usan las fotos de `../consultas_imagen/`.

Sirve para construir y probar el cargador, la partición y el arnés de evaluación mientras se
reúne el corpus real M2. **No es el corpus de la tesis ni sus resultados son indicadores:** la
tesis exige consultas reales de los microemprendimientos de M1, anonimizadas (Ley N.º 29733),
con respuestas de referencia confirmadas por el dueño.

- `consultas.csv`: el corpus, en el formato de `app/evaluacion/corpus.py`.
- `consultas_particionado.csv` y `.particion.json`: partición 20/80 con la semilla de
  `config/evaluacion.yaml` (`python -m scripts.corpus particionar`).
