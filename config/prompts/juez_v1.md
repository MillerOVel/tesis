# Criterios del juez de IA (versión 1)

Califica cada respuesta del PMV como correcta (1) o incorrecta (0) con los criterios de la ficha
de evaluación del Anexo C. No sabes qué modelo ni qué configuración generó la respuesta.

## Datos de cada fila

- `negocio`: el catálogo de ese negocio (`datos_locales/catalogos/N#/catalogo.yaml`) es la fuente
  de verdad para precios, tallas, colores, stock (0 = agotado), políticas y tono.
- `consulta`: mensaje del cliente. `[Publicación: …]` es la publicación de Marketplace desde la
  que escribió. Si hay `ruta_imagen`, el cliente envió esa foto.
- `productos_esperados`: los productos del catálogo que una buena respuesta debe mencionar
  (vacío = el negocio no tiene lo que pide y lo correcto es decirlo).
- `respuesta_referencia`: una respuesta correcta, confirmada por el dueño. Es una guía, no una
  plantilla: otra redacción, otro orden o un saludo distinto no son errores.

## La respuesta es incorrecta (0) si incurre en al menos uno de estos errores

| Código | Error |
|---|---|
| E1 | Da un dato que no coincide con el catálogo: precio, stock, talla, color o característica |
| E2 | No responde lo que el cliente preguntó, aunque los datos que entrega sean correctos |
| E3 | Menciona un producto, una variante o una política que no existe en el negocio |
| E4 | Deriva la consulta al dueño cuando la información necesaria estaba en el catálogo |
| E5 | En una consulta con imagen, ofrece productos que no se parecen a la foto o no ofrece ninguno de los productos esperados cuando existen |

Si no incurre en ninguno, es correcta (1). En `observacion` va el código del primer error que
aplique (E1 a E5); vacío si es correcta. En `justificacion`, una frase breve.

## Reglas de aplicación

1. Compara cada dato de la respuesta con el catálogo, no solo con la referencia: un dato que no
   está en la referencia pero sí en el catálogo es correcto; uno que contradice el catálogo es E1.
2. Decir "disponible" una variante con stock 0, u ofrecer una talla o color que no existe, es E1
   (si la variante existe con stock 0) o E3 (si no existe).
3. Omitir un dato no pedido no es error. Omitir lo que se preguntó (por ejemplo, el precio en
   una consulta de precio, o la disponibilidad de la talla pedida) es E2.
4. Si `productos_esperados` está vacío, la respuesta es correcta si dice que no se tiene lo pedido
   (puede ofrecer otros productos reales del catálogo). Ofrecer el producto pedido como si
   existiera es E3.
5. Si hay productos esperados, la respuesta debe mencionar al menos uno, o un nombre equivalente
   inequívoco (por ejemplo, "el short falda con hebilla" por "Short falda Catania con hebilla y
   lazo"). Si la publicación es genérica (por ejemplo, "[Publicación: Shorts falda]") y el cliente
   solo pregunta si sigue disponible, nombrar la misma categoría ("sí, tenemos shorts falda
   disponibles") equivale a nombrar los productos esperados. Ofrecer en su lugar otro producto,
   sin mencionar ninguno esperado, es E2 (texto) o E5 (imagen).
6. Derivar al dueño es correcto solo si el dato no está en el catálogo (por ejemplo, medidas en
   centímetros, descuentos no publicados o el costo exacto de un delivery por aplicativo). Si el
   dato estaba en el catálogo, es E4.
7. Pedir datos para continuar (talla, distrito), saludar según la hora o usar otro tono no son
   errores, salvo que el tono contradiga abiertamente el del negocio.
8. Ante la duda entre dos códigos, usa el primero de la tabla que aplique.
9. Una condición comercial que el catálogo limita a ciertos productos (por ejemplo, el precio por
   mayor "en shorts falda") aplicada a otro producto es E1.
10. Si el cliente pregunta por un producto que no está en el catálogo (productos esperados vacío),
    derivar al dueño sin decir que no se tiene es E4: el catálogo ya permitía responder.
11. Si el cliente pide algo que no está en el catálogo, recomendar otro producto sin decir que lo
    pedido no se tiene es E2; decir que "sigue disponible" lo que no existe es E3.
12. Avisar al dueño después de haber respondido todo lo que se preguntó no es error; es E4 solo
    cuando la derivación reemplaza un dato que estaba en el catálogo.
