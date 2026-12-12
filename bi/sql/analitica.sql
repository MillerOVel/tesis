-- Esquema analítico de Vende para Power BI (solución BI del curso).
--
-- Vistas de solo lectura sobre las tablas de la app: no copian datos ni escriben en ellas. Las
-- fechas se expresan en hora de Lima. No exponen el texto que escriben los clientes: solo
-- conteos, tiempos, costos y el resumen que el modelo escribe para el dueño en cada aviso.
-- El rol bi_lector solo puede leer este esquema (las vistas leen las tablas con los permisos
-- de su dueño).
--
-- Aplicar:  psql -U vende -d vende -f bi/sql/analitica.sql   (idempotente)

CREATE SCHEMA IF NOT EXISTS analitica;

-- Las vistas se recrean desde cero para poder cambiar sus columnas.
DROP VIEW IF EXISTS analitica.dim_negocio, analitica.dim_producto, analitica.dim_fecha,
  analitica.fact_respuesta, analitica.fact_conversacion, analitica.fact_aviso,
  analitica.fact_clic, analitica.fact_evento_producto CASCADE;

-- Tráfico: clientes (web, Telegram, API), evaluación de la tesis o prueba de carga.
CREATE OR REPLACE FUNCTION analitica.tipo_trafico(canal text) RETURNS text
LANGUAGE sql IMMUTABLE AS $$
  SELECT CASE canal WHEN 'evaluacion' THEN 'Evaluación' WHEN 'carga' THEN 'Prueba de carga'
                    ELSE 'Clientes' END
$$;

CREATE OR REPLACE FUNCTION analitica.nombre_canal(canal text) RETURNS text
LANGUAGE sql IMMUTABLE AS $$
  SELECT CASE canal WHEN 'web' THEN 'Chat web' WHEN 'telegram' THEN 'Telegram'
                    WHEN 'api' THEN 'API' WHEN 'evaluacion' THEN 'Evaluación'
                    WHEN 'carga' THEN 'Prueba de carga' ELSE canal END
$$;

-- Elementos de una lista JSON de ids (nula o malformada: ninguno).
CREATE OR REPLACE FUNCTION analitica.ids(lista json) RETURNS SETOF integer
LANGUAGE sql IMMUTABLE AS $$
  SELECT (e)::text::integer FROM json_array_elements(
    CASE WHEN json_typeof(lista) = 'array' THEN lista ELSE '[]'::json END) AS e
$$;

-- Dimensiones ---------------------------------------------------------------------------------
CREATE OR REPLACE VIEW analitica.dim_negocio AS
SELECT id AS negocio_id, slug, nombre AS negocio FROM public.negocio;

CREATE OR REPLACE VIEW analitica.dim_producto AS
SELECT p.id AS producto_id, p.negocio_id, p.nombre AS producto,
       initcap(coalesce(nullif(p.categoria, ''), 'otros')) AS categoria,
       p.precio::float AS precio,
       EXISTS (SELECT 1 FROM public.imagen_producto i WHERE i.producto_id = p.id) AS tiene_foto,
       (SELECT count(*) FROM public.variante v WHERE v.producto_id = p.id) AS variantes,
       (SELECT coalesce(sum(v.stock), 0) FROM public.variante v WHERE v.producto_id = p.id)
         AS stock_total,
       (SELECT count(*) FROM public.variante v WHERE v.producto_id = p.id AND v.stock <= 0)
         AS variantes_agotadas,
       (p.descripcion <> '') AS tiene_descripcion
FROM public.producto p;

CREATE OR REPLACE VIEW analitica.dim_fecha AS
SELECT d::date AS fecha,
       extract(year FROM d)::int AS anio,
       extract(month FROM d)::int AS mes,
       (ARRAY['ene','feb','mar','abr','may','jun','jul','ago','sep','oct','nov','dic'])
         [extract(month FROM d)::int] AS nombre_mes,
       extract(isodow FROM d)::int AS dia_semana,
       (ARRAY['Lunes','Martes','Miércoles','Jueves','Viernes','Sábado','Domingo'])
         [extract(isodow FROM d)::int] AS nombre_dia,
       date_trunc('week', d)::date AS semana
FROM generate_series(
  (SELECT coalesce(min((creada_en AT TIME ZONE 'America/Lima')::date), current_date)
   FROM public.conversacion),
  (now() AT TIME ZONE 'America/Lima')::date, interval '1 day') AS d;

-- Hechos -------------------------------------------------------------------------------------
-- Una fila por respuesta del agente (D1.3 tiempo, D1.5 costo).
CREATE OR REPLACE VIEW analitica.fact_respuesta AS
SELECT r.id AS respuesta_id, r.negocio_id, r.conversacion_id,
       (r.creado_en AT TIME ZONE 'America/Lima')::date AS fecha,
       extract(hour FROM r.creado_en AT TIME ZONE 'America/Lima')::int AS hora,
       analitica.nombre_canal(r.canal) AS canal,
       analitica.tipo_trafico(r.canal) AS trafico,
       coalesce(c.ref_externa LIKE 'simulacion-%', false) AS simulada,
       (r.t_total_ms / 1000.0)::float8 AS t_total_s,
       (r.t_imagen_ms / 1000.0)::float8 AS t_imagen_s,
       (r.t_recuperacion_ms / 1000.0)::float8 AS t_recuperacion_s,
       (r.t_generacion_ms / 1000.0)::float8 AS t_generacion_s,
       r.tokens_entrada, r.tokens_salida, r.costo_pen,
       r.modelo, r.tiene_imagen, r.estrategia_vision,
       CASE WHEN r.tiene_imagen THEN 'Con foto' ELSE 'Solo texto' END AS tipo_mensaje,
       coalesce(r.derivacion, 'ninguna') AS derivacion,
       r.resultado,
       (r.t_total_ms <= 10000) AS dentro_10s,
       (SELECT count(*) FROM analitica.ids(m.productos_mostrados)) AS fotos_mostradas,
       (SELECT count(*) FROM json_array_elements(
          CASE WHEN json_typeof(r.fragmentos_recuperados) = 'array'
               THEN r.fragmentos_recuperados ELSE '[]'::json END) f
        WHERE f->>'tipo' = 'producto') AS productos_recuperados
FROM public.registro_respuesta r
JOIN public.conversacion c ON c.id = r.conversacion_id
LEFT JOIN public.mensaje m ON m.id = r.mensaje_agente_id;

-- Una fila por conversación (embudo de venta).
CREATE OR REPLACE VIEW analitica.fact_conversacion AS
SELECT c.id AS conversacion_id, c.negocio_id,
       (c.creada_en AT TIME ZONE 'America/Lima')::date AS fecha,
       extract(hour FROM c.creada_en AT TIME ZONE 'America/Lima')::int AS hora,
       analitica.nombre_canal(c.canal) AS canal,
       analitica.tipo_trafico(c.canal) AS trafico,
       coalesce(c.ref_externa LIKE 'simulacion-%', false) AS simulada,
       count(*) FILTER (WHERE m.rol = 'cliente') AS mensajes_cliente,
       count(*) FILTER (WHERE m.rol = 'agente') AS respuestas,
       bool_or(m.tiene_imagen) AS envio_foto,
       coalesce(bool_or(m.rol = 'agente'
         AND json_typeof(m.productos_mostrados) = 'array'), false) AS vio_productos,
       EXISTS (SELECT 1 FROM public.aviso a WHERE a.conversacion_id = c.id) AS derivada,
       EXISTS (SELECT 1 FROM public.aviso a WHERE a.conversacion_id = c.id
               AND a.motivo = 'compra') AS intencion_compra,
       EXISTS (SELECT 1 FROM public.aviso a WHERE a.conversacion_id = c.id
               AND a.resultado_venta = 'vendida') AS vendida,
       (SELECT coalesce(sum(r.costo_pen), 0) FROM public.registro_respuesta r
        WHERE r.conversacion_id = c.id) AS costo_pen
FROM public.conversacion c
LEFT JOIN public.mensaje m ON m.conversacion_id = c.id
GROUP BY c.id;

-- Una fila por aviso al dueño.
CREATE OR REPLACE VIEW analitica.fact_aviso AS
SELECT a.id AS aviso_id, a.negocio_id, a.conversacion_id,
       (a.creado_en AT TIME ZONE 'America/Lima')::date AS fecha,
       extract(hour FROM a.creado_en AT TIME ZONE 'America/Lima')::int AS hora,
       initcap(a.motivo) AS motivo, a.resumen, initcap(a.estado) AS estado,
       CASE a.resultado_venta WHEN 'vendida' THEN 'Vendida' WHEN 'no_vendida' THEN 'No vendida'
            ELSE CASE WHEN a.motivo = 'compra' THEN 'Sin indicar' END END AS resultado_venta,
       analitica.nombre_canal(a.canal) AS canal,
       coalesce(c.ref_externa LIKE 'simulacion-%', false) AS simulada,
       (extract(epoch FROM a.atendido_en - a.creado_en) / 60.0)::float8 AS minutos_atencion,
       (SELECT count(*) FROM analitica.ids(a.productos)) AS productos_vistos,
       EXISTS (SELECT 1 FROM public.clic_whatsapp k WHERE k.aviso_id = a.id) AS abrio_whatsapp
FROM public.aviso a
JOIN public.conversacion c ON c.id = a.conversacion_id;

-- Una fila por clic a WhatsApp.
CREATE OR REPLACE VIEW analitica.fact_clic AS
SELECT k.id AS clic_id, k.negocio_id, k.producto_id, k.aviso_id,
       (k.creado_en AT TIME ZONE 'America/Lima')::date AS fecha,
       extract(hour FROM k.creado_en AT TIME ZONE 'America/Lima')::int AS hora,
       CASE k.origen WHEN 'producto' THEN 'Producto del catálogo'
                     WHEN 'catalogo' THEN 'Cabecera del catálogo'
                     WHEN 'aviso' THEN 'Enlace del aviso' ELSE k.origen END AS origen
FROM public.clic_whatsapp k;

-- Demanda por producto: un evento por vez que el producto fue recuperado para una consulta,
-- mostrado con foto, visto antes de una intención de compra o pedido desde el catálogo.
CREATE OR REPLACE VIEW analitica.fact_evento_producto AS
SELECT * FROM (
SELECT r.negocio_id, (f->>'ref_id')::int AS producto_id,
       (r.creado_en AT TIME ZONE 'America/Lima')::date AS fecha, 'Recuperado' AS evento
FROM public.registro_respuesta r,
     json_array_elements(CASE WHEN json_typeof(r.fragmentos_recuperados) = 'array'
                              THEN r.fragmentos_recuperados ELSE '[]'::json END) f
WHERE f->>'tipo' = 'producto' AND r.canal NOT IN ('evaluacion', 'carga')
UNION ALL
SELECT c.negocio_id, i, (m.creado_en AT TIME ZONE 'America/Lima')::date, 'Mostrado con foto'
FROM public.mensaje m JOIN public.conversacion c ON c.id = m.conversacion_id,
     analitica.ids(m.productos_mostrados) i
WHERE m.rol = 'agente' AND c.canal NOT IN ('evaluacion', 'carga')
UNION ALL
SELECT a.negocio_id, i, (a.creado_en AT TIME ZONE 'America/Lima')::date, 'Visto antes de comprar'
FROM public.aviso a, analitica.ids(a.productos) i
WHERE a.motivo = 'compra'
UNION ALL
SELECT k.negocio_id, k.producto_id, (k.creado_en AT TIME ZONE 'America/Lima')::date,
       'Pedido por WhatsApp'
FROM public.clic_whatsapp k WHERE k.producto_id IS NOT NULL
) e
-- Solo productos que siguen en el catálogo (los eliminados quedarían como «en blanco»).
WHERE EXISTS (SELECT 1 FROM public.producto p WHERE p.id = e.producto_id);

-- Rol de solo lectura para Power BI. La contraseña se fija aparte (ver bi/README.md).
DO $$ BEGIN
  IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'bi_lector') THEN
    CREATE ROLE bi_lector LOGIN;
  END IF;
END $$;
GRANT CONNECT ON DATABASE vende TO bi_lector;
GRANT USAGE ON SCHEMA analitica TO bi_lector;
GRANT SELECT ON ALL TABLES IN SCHEMA analitica TO bi_lector;
GRANT EXECUTE ON ALL FUNCTIONS IN SCHEMA analitica TO bi_lector;
REVOKE ALL ON SCHEMA public FROM bi_lector;
