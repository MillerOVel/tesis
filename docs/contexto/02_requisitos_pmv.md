# Requisitos del PMV derivados de la tesis

Fuente: Tabla 1 (operacionalización y evaluación del artefacto), Tabla 2 (matriz de
consistencia) y secciones 1.4.3, 1.4.5, 2.3.3, 2.3.5 y 2.3.6 de `docs/tesis/main.tex`.
No cambiar fórmulas ni criterios sin actualizar la tesis.

## Alcance funcional

| Módulo | Debe hacer | Mide |
|---|---|---|
| Panel sin código | Registro del negocio; carga de fotos del catálogo con extracción automática de atributos (editables); precios, variantes (talla, color), stock; políticas de envío, horarios, tono | D2 |
| Motor conversacional (RAG) | Recibe mensaje, recupera productos/políticas del catálogo del negocio, genera respuesta en español fundamentada en lo recuperado; no inventa productos ni precios | D1, D3 |
| Componente de visión | Interpreta la foto del cliente, la convierte en atributos/embedding y busca productos parecidos; se puede desactivar | D3 |
| Canales | Chat web y bot de Telegram | D1 |
| Registro de métricas | Tiempos por etapa, tokens, costo, modelo, versión, resultado | D1, D3 |
| Arnés de evaluación | Ejecuta corpus, repeticiones, visión on/off, exporta resultados | D3, D1 |

## Indicadores, fórmulas y criterios

| Ind. | Nombre | Fórmula | Fuente de la medida | Criterio |
|---|---|---|---|---|
| D1.1 | Completitud funcional de la arquitectura (%) | (1 − A/B)×100; A = requisitos funcionales sin componente asignado; B = requisitos especificados | ISO/IEC 25023 FCp-1-G | — |
| D1.2 | Acoplamiento de componentes (%) | (A/B)×100; A = componentes modificables sin impacto en otros; B = componentes especificados como independientes | ISO/IEC 25023 MMo-1-G | — |
| D1.3 | Tiempo medio de respuesta (s) | ΣAᵢ/n; Aᵢ = tiempo medido en la tarea i; n = tareas del escenario típico ejecutadas en el PMV | ISO/IEC 25023 PTb-1-G | ≤ 10 s (Nielsen, 1993); referencia 1.9 s (Jadav, 2025) |
| D1.4 | Capacidad de acceso simultáneo (conversaciones) | ΣAᵢ/n; Aᵢ = máximo de conversaciones simultáneas atendidas en el escenario de carga i | ISO/IEC 25023 PCa-2-G | ≥ demanda pico L = λ·W (Little, 1961); λ = llegada de conversaciones en hora pico, W = duración media (datos M1/M2) |
| D1.5 | Costo por conversación (S/) | C/N; C = costo de infraestructura y modelos registrado en las pruebas; N = conversaciones atendidas | Vu et al. (2026) | < costo de atención manual = (RMV S/ 1 230 ÷ horas mensuales con jornada de 48 h/semana) × tiempo de atención por conversación (M1) |
| D2.1 | Completitud funcional del módulo de personalización (%) | (1 − A/B)×100; A = parámetros que no se configuran sin código; B = parámetros requeridos (catálogo, precios, envío, tono) | ISO/IEC 25023 FCp-1-G | — |
| D2.2 | Tareas de configuración completadas (%) | (A/B)×100; A = tareas completadas sin ayuda; B = tareas intentadas | ISO/IEC 25022 Ef-1-G | — (referencia: 92 % en Vu et al., 2026) |
| D2.3 | Errores por tarea (n) | ΣAⱼ/m; Aⱼ = errores del participante j; m = participantes | ISO/IEC 25022 Ef-3-G | — |
| D2.4 | Tiempo de la tarea de configuración (min) | ΣTⱼ/m; m = participantes que la completan | ISO/IEC 25022 Ey-1-G | — |
| D2.5 | Usabilidad percibida del panel (SUS 0–100) | 2.5 × [Σ(ítems impares − 1) + Σ(5 − ítems pares)] | Brooke (1996) | ≥ 68 (Sauro y Lewis, 2016) |
| D3.1 | Consultas resueltas sin intervención humana (%) | (A/B)×100; A = consultas que el PMV resuelve por completo; B = consultas evaluadas | ISO/IEC 25022 Ef-1-G | ≥ 65 % (Vy et al., 2025) |
| D3.2 | Consultas con imagen resueltas en la conversación (%) | (A/B)×100 sobre consultas con imagen | ISO/IEC 25022 Ef-1-G | ≥ 65 % |
| D3.3 | Ganancia frente a solo texto (pp) | D3.2(multimodal) − D3.2(solo texto), mismas consultas, visión on/off | Diferencia de D3.2 | > 0 (Balachandran y Masum, 2025a) |
| D4.1 | V de Aiken por criterio (0–1) | S/[n(c − 1)] | Aiken (1985); Escurra (1988) | ≥ 0.80 |
| D4.2 | Escenarios de importancia alta satisfechos (%) | (A/B)×100 sobre escenarios de importancia alta del árbol de utilidad | ATAM (Kazman et al., 2000) | 100 % |
| D4.3 | Riesgos arquitectónicos identificados (n) | Conteo | ATAM | Sin meta; documentar mitigación |

## Protocolo de evaluación (lo que el código debe soportar)

1. **Respuesta de referencia** por consulta, construida desde el catálogo y confirmada por el
   dueño del negocio (M1). Guardarla junto a cada consulta del corpus.
2. **Calificación** correcta/incorrecta por dos evaluadores independientes; acuerdo con kappa
   de Cohen ≥ 0.61 (Landis y Koch, 1977). El arnés debe exportar una planilla para calificar.
3. **Reproducibilidad:** misma versión de modelo, temperatura (0), instrucciones y
   configuración de recuperación en todas las corridas; 5 ejecuciones por consulta; reportar
   media y desviación estándar (Ouyang et al., 2025: temperatura 0 reduce pero no elimina la
   variación).
4. **Partición** 20/80 estratificada por tipo de consulta (Raschka, 2018). Tipos:
   disponibilidad, características, precio, recomendación, consulta con imagen.
5. **D3.3:** repetir la evaluación de consultas con imagen con visión desactivada.
6. **Prueba de carga:** scripts que generen conversaciones simultáneas y registren tiempo,
   conversaciones atendidas y consumo de modelos.
7. **Usabilidad:** tareas de configuración con M1 en el panel real (registrar éxito, errores,
   tiempo) + cuestionario SUS.

## Formato de datos sugerido para el corpus (anonimizado)

`id, negocio, tipo_consulta, texto, ruta_imagen, respuesta_referencia, productos_esperados,
particion` (CSV UTF-8). Implementado en `app/evaluacion/corpus.py`:

- `negocio`: slug del negocio en el PMV; `tipo_consulta`: disponibilidad, caracteristicas,
  precio, recomendacion o imagen.
- `ruta_imagen`: relativa a la carpeta del CSV, obligatoria si y solo si el tipo es imagen.
- `productos_esperados`: nombres de productos del catálogo separados por `;` (vacío si lo
  correcto es responder que no hay un producto así).
- `particion`: desarrollo o evaluacion, la llena `python -m scripts.corpus particionar`.
- El corpus real va en `datos_locales/corpus/` (fuera del repositorio).
