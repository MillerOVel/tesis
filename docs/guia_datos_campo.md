# Guía para llenar la plantilla de datos de campo

Archivo: `datos_locales/plantilla_datos_campo.xlsx` (no se sube al repositorio).

## Reglas para todas las hojas

- **Llene solo las celdas amarillas.** La fila gris en cursiva es un ejemplo ficticio; puede dejarla.
- **Pase el cursor sobre cada encabezado:** el comentario dice qué va en esa columna.
- **No escriba nombres** de personas ni de negocios, teléfonos, @usuarios ni direcciones. Use solo
  los códigos: N1–N6 para los negocios, P1–P6 para los participantes, E1–E2 para los evaluadores y
  X1–X5 para los expertos.
- **La lista de código ↔ nombre real** guárdela usted, en un archivo aparte fuera de `datos_locales/`.
  Ese archivo nunca me lo pase.
- **Números sin unidades:** escriba `35`, no `S/ 35`, y `6.5`, no `6 min 30 s`. Use punto decimal.
- Si un dato no se sabe, deje la celda vacía y explíquelo en `observaciones`. No lo estime para
  llenarla.

| Hoja | Cuándo se llena | Quién la llena |
|---|---|---|
| 1_Entrevistas | Durante la entrevista o al terminarla | Usted |
| 2_Corpus | Después de la transcripción con Gemini | Yo (usted solo lleva la confirmación al dueño) |
| 3_Catalogo y 3b_Politicas | Con cada dueño, después de la entrevista | Usted |
| 5_Evaluadores | Al elegir al segundo evaluador | Usted |
| 7_Usabilidad y 7b_SUS | En la prueba de usabilidad con cada dueño | Usted |
| 8_Expertos, 8b_Juicio y 8c_ATAM | Con las fichas de los expertos (diciembre) | Usted |

---

## 1_Entrevistas (una fila por negocio)

**Antes de empezar cada entrevista**
1. Lea al dueño los cinco puntos del consentimiento del Anexo A: propósito, participación
   voluntaria, grabación solo si la autoriza, anonimato y sus datos de contacto.
2. Si acepta de palabra, que lo diga al inicio de la grabación. Si no quiere que lo graben, use un
   consentimiento firmado (foto o PDF en `datos_locales/firmas/`).
3. Siga la guía del Anexo A (bloques 1 a 7). Las columnas de la hoja siguen ese orden.

**Columnas que más se confunden**

| Columna | Qué es | Cómo preguntarlo |
|---|---|---|
| `conv_dia` | Conversaciones **nuevas** de clientes en un día normal. Es el número de clientes que escriben, no de mensajes. | "En un día normal, ¿cuántos clientes distintos le escriben?" |
| `lambda_hora_pico` | Conversaciones nuevas que llegan **en la hora de más movimiento** | "En su hora más movida, ¿cuántos clientes nuevos le escriben en esa hora?" |
| `W_min` | **Duración** de una conversación: del primer mensaje del cliente hasta que su consulta queda resuelta, incluidas las esperas | "Desde que le escriben hasta que le resuelve la duda, ¿cuánto pasa normalmente?" |
| `atencion_min` | Minutos que el dueño **trabaja** en esa conversación: escribir, buscar fotos, revisar stock. Siempre es menor o igual que `W_min`. | "Y de ese tiempo, ¿cuántos minutos está usted realmente respondiendo?" |
| `pct_con_foto` | % de conversaciones en que el cliente manda una foto (0 a 100) | "De cada 10 clientes, ¿cuántos le mandan una foto?" y multiplique por 10 |

**Contrástelo con los chats:** si el dueño dice "10 por hora", mire en sus capturas la hora de más
movimiento y cuente. Si no coincide, anote las dos cifras en `observaciones`; la tesis dice que los
valores "se contrastaron con sus historiales".

**Al terminar:** guarde la transcripción en `datos_locales/entrevistas/N1.docx` (o `.txt`), sin el
nombre del dueño ni del negocio. Antes de pasarla, reemplace los nombres por [NOMBRE] y [TIENDA].

---

## 3_Catalogo (una fila por variante)

**Variante** = una combinación de talla y color. Un polo en S, M y L, en negro y blanco, ocupa
**6 filas**.

**Paso a paso por producto**
1. Póngale una **clave**: corta, en minúsculas, sin tildes ni espacios, con guiones. Por ejemplo,
   `polo-basico` o `zapatilla-urbana-blanca`. Debe ser única dentro del negocio.
2. Llene la primera fila completa: negocio, clave, nombre, categoría, precio, descripción, atributos,
   talla, color y stock.
3. En las demás variantes **repita** negocio, clave, nombre, categoría, precio, descripción y
   atributos (copiar y pegar), y cambie solo talla, color y stock.
4. `precio_variante`: solo si esa talla o color cuesta distinto (por ejemplo, XL a S/ 39). Si no,
   déjelo vacío.
5. `atributos`, con este formato exacto: `material: algodón; manga: corta; uso: diario`. Use dos
   puntos entre nombre y valor, y punto y coma entre atributos.
6. Si el producto no tiene talla, escriba `única`. Si no tiene color, `único`.
7. `stock`: unidades **a la fecha de corte**; 0 si está agotado. Mantenga las variantes agotadas:
   el agente debe poder decir "esa talla está agotada".
8. `n_fotos`: solo en la primera fila del producto.

**Fotos del catálogo**
- Van en `datos_locales/catalogos/N1/fotos/`, con el nombre `<clave>_1.jpg`, `<clave>_2.jpg`.
- Use una o tres fotos por producto, las de sus publicaciones, sin personas ni rostros. Si la modelo
  sale de cuerpo entero, sirve recortada por debajo del cuello.

**¿Qué productos?** Como mínimo, todos los que aparecen en las consultas de los chats de ese negocio.
Lo ideal es el catálogo completo, porque así la búsqueda del agente es realista. No agregue productos
que no existan.

**Fecha de corte:** es una sola fecha por negocio y se anota en `3b_Politicas`. Las respuestas de
referencia se escriben contra este catálogo. **Si después cambia un precio o stock, avíseme antes de
tocar la hoja**, porque hay que corregir las referencias afectadas.

---

## 3b_Politicas (una fila por negocio)

- `nombre_ficticio`: el nombre con que se presentará el agente, por ejemplo "Tienda N1". **Nunca el
  nombre real.**
- `tono`: cómo le habla a sus clientes, con ejemplos reales. Por ejemplo: "tutea, dice 'amiga', usa
  ❤️ y 😊, no usa mayúsculas".
- `envio`, `horario`, `pago`, `cambios`: **con las palabras del dueño**, completas, con zonas,
  plazos, montos y condiciones. El agente responde exactamente con lo que escriba aquí.
- `otras`: separados, ventas por mayor, medidas de las tallas, cuidado de las prendas, etc.

---

## 2_Corpus (la lleno yo)

Lo único que le toca a usted:
1. Cuando yo termine las respuestas de referencia de un negocio, se las paso filtradas a ese dueño.
2. El dueño las lee y le dice si están bien o qué corregir.
3. Usted marca `confirmado_por_dueno` = **Sí** y copia sus correcciones en `notas`.

---

## 5_Evaluadores

- **E1** es usted. Llene su fila: rubro (investigador), años de experiencia y estudios.
- **E2** es el microemprendedor que calificará. Anote su negocio (`negocio_propio`), rubro, años en
  ventas, nivel de estudios y consentimiento.
- `fecha_capacitacion`: el día en que le explique los criterios E1 a E5 del Anexo C, con ejemplos
  **solo del subconjunto de desarrollo**. Nunca use respuestas de la evaluación final para
  capacitarlo.
- `conoce_condicion`: debe ser **No**. E2 no ve sus calificaciones ni sabe si la respuesta se generó
  con visión o sin ella.
- `alcance`: queda pendiente de la decisión sobre el juez de IA (todas las respuestas o una muestra).

---

## 7_Usabilidad (una fila por participante y tarea; ya están creadas)

**Preparación (una vez)**
- No cree cuentas antes: en T1 el participante se registra él mismo desde la página de registro del
  panel. Tenga abierta esa página en su teléfono o computadora, y que el participante use un correo
  suyo o uno de prueba que usted le dé.
- Para T2, tenga en el teléfono del participante **una foto de un producto de su propio catálogo**.
- Lleve un cronómetro (el del teléfono sirve) y la hoja impresa, o el Excel abierto.
- Lea antes las instrucciones de cada tarea y dígalas siempre igual a todos.

| Tarea | Qué le pide al participante |
|---|---|
| T1 | "Registre su negocio en la plataforma." |
| T2 | "Agregue este producto usando su foto, y corrija lo que la plataforma proponga si hace falta." |
| T3 | "Registre las tallas, colores y stock de ese producto." |
| T4 | "Configure sus políticas de envío, horario y pago, y el tono con que el asistente debe hablar." |
| T5 | "Pruebe el asistente: hágale una pregunta como si fuera un cliente." |

**Durante cada tarea**
1. Lea la instrucción y **arranque el cronómetro**.
2. **No ayude.** Si el participante pregunta, responda "haga lo que le parezca". Si insiste o se
   traba, ayúdele, pero esa tarea queda como **0** en `completada_sin_ayuda`.
3. Cuente un **error** cada vez que: llena un campo equivocado, intenta guardar sin un dato
   obligatorio, entra a una pantalla que no corresponde y tiene que volver, o abandona un paso.
   Anote qué pasó en `descripcion_errores`.
4. **Detenga el cronómetro** cuando diga "listo" o cuando se rinda.
5. Escriba el tiempo en minutos con decimales: 3 min 30 s = `3.5`; 4 min 15 s = `4.25`.
6. Si dice algo útil en voz alta ("no entiendo esto", "qué fácil"), cópielo en
   `comentarios_participante`.

El recuadro **Resumen**, debajo de la tabla, calcula solo las tareas completadas (D2.2), los errores
(D2.3) y el tiempo (D2.4).

---

## 7b_SUS (una fila por participante)

1. Se aplica **al terminar las cinco tareas**, nunca antes.
2. Use el texto de la versión validada en español (Anexo F). **Sin ese apéndice no aplique el SUS**:
   necesito que me pase el de Sevilla-Gonzalez et al. (2020).
3. Escala del 1 (totalmente en desacuerdo) al 5 (totalmente de acuerdo). El participante responde
   los 10 ítems solo, sin que usted le explique ninguno.
4. Copie las 10 respuestas tal cual. **No invierta los ítems pares**: la fórmula ya lo hace.
5. La columna `completo` avisa si falta algún ítem. El puntaje y la media se calculan solos.

---

## 8_Expertos, 8b_Juicio y 8c_ATAM (diciembre)

**8_Expertos:** formación, especialidad (arquitectura de software, inteligencia artificial o comercio
electrónico), años de experiencia e institución. La institución no se publica. Marque
`ficha_firmada` = Sí cuando tenga la ficha firmada en `datos_locales/firmas/`.

**8b_Juicio:** las 45 filas (9 elementos × 5 expertos) ya están creadas.
1. Copie de cada ficha del Anexo D la nota de 1 a 4 en pertinencia, coherencia, suficiencia y
   factibilidad.
2. Copie las observaciones escritas, tal cual.
3. A la derecha se calculan solas la V de Aiken por elemento y criterio, la media y el mínimo por
   criterio (D4.1). Si algún valor queda bajo 0.80, avíseme: hay que revisar ese elemento del diseño.

**8c_ATAM:** en una reunión con los expertos (puede ser virtual), revisen juntos los siete escenarios
RC01 a RC07.
- Acuerden para cada uno la **importancia** y la **dificultad**: A (alta), M (media) o B (baja).
- En `acordado_por` anote quiénes participaron (por ejemplo, X1, X2, X4).
- En `riesgos_o_sensibilidad`, las decisiones del diseño que, según ellos, podrían impedir cumplir
  el escenario.
- El resultado (satisfecho o no) lo completo yo con las mediciones.

---

## Qué me pasa al final de cada negocio

1. El Excel, con las filas de ese negocio llenas.
2. `datos_locales/entrevistas/N1.*`, ya anonimizada.
3. `datos_locales/catalogos/N1/fotos/`.
4. `transcripcion_chats.jsonl`, el archivo de Gemini, con las conversaciones de N1.

Con esas cuatro cosas armo el corpus de ese negocio y las respuestas de referencia para que el dueño
las confirme.
