# Solución BI de Vende (curso, no es parte de la tesis)

Tablero de Power BI sobre los datos reales de la app: vistas analíticas en PostgreSQL, un túnel
SSH y un proyecto PBIP versionado. La propuesta completa (con dbt y orquestación) está en el
documento «Propuesta: solución BI de Vende»; esta es la versión ligera para exponer en clase.

| Pieza | Archivo |
|---|---|
| Vistas del esquema `analitica` y rol `bi_lector` (solo lectura) | `sql/analitica.sql` |
| Túnel `localhost:5433` → base del servidor | `tunel.ps1` |
| Generador del proyecto (modelo TMDL + reporte PBIR) | `generar_pbip.py` |
| Proyecto de Power BI | `powerbi/VendeBI.pbip` |

## Páginas

1. **Resumen del negocio**: conversaciones, intención de compra, ventas concretadas, horas
   ahorradas y costo por conversación; actividad por día, día de la semana, hora y canal.
2. **Embudo de venta**: conversación → productos mostrados → intención de compra → venta; tasa
   de cierre, minutos de atención del dueño, clics a WhatsApp y detalle de los avisos.
3. **Demanda**: productos y categorías más consultados, pedidos por WhatsApp y demanda perdida
   (agotados consultados y lo que el agente no supo responder).
4. **Desempeño técnico**: tiempo medio y p95, % dentro de 10 s, errores y tiempo por etapa.
5. **Costo**: costo por respuesta y por conversación frente a la atención manual (S/ 0.69) y
   ahorro estimado por semana.

## Uso

1. Aplicar las vistas (una vez, o tras cambiar el SQL), desde la carpeta del repositorio:

   ```powershell
   Get-Content bi\sql\analitica.sql | ssh vende@158.220.101.204 "cd ~/tesis && docker compose -f docker-compose.yml -f docker-compose.prod.yml exec -T db psql -U vende -d vende -v ON_ERROR_STOP=1 -q -1"
   ```

   La contraseña de `bi_lector` está en el servidor, en `~/.vende_bi_clave` (no se versiona):

   ```powershell
   ssh vende@158.220.101.204 "cat ~/.vende_bi_clave"
   ```

2. Abrir el túnel y dejar la ventana abierta: `.\bi\tunel.ps1`
3. Abrir `bi\powerbi\VendeBI.pbip` en Power BI Desktop y pulsar **Actualizar**. La primera vez
   pide credenciales: pestaña **Base de datos**, usuario `bi_lector` y la contraseña anterior.
   Si avisa que la conexión no está cifrada, aceptar: el tráfico ya va cifrado por SSH.
4. Para regenerar el proyecto tras cambiar el modelo o las páginas: `python bi/generar_pbip.py`.

Los datos simulados de `moda-demo` llevan la columna `simulada`; se borran con
`python -m scripts.simular_actividad --borrar` (en el contenedor `app`). Las vistas no exponen el
texto de los clientes, solo conteos, tiempos, costos y el resumen de cada aviso.
