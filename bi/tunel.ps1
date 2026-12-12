# Túnel SSH a la base de Vende para Power BI Desktop: localhost:5433 -> PostgreSQL del servidor.
# La base no publica su puerto; se llega al contenedor por su dirección en la red de Docker.
# Dejar esta ventana abierta mientras se actualizan los datos en Power BI.
param([string]$Servidor = "vende@158.220.101.204", [int]$Puerto = 5433)

$ip = (ssh $Servidor "docker inspect -f '{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}' tesis-db-1").Trim()
if (-not $ip) { throw "No se encontró el contenedor de la base (tesis-db-1)." }
Write-Host "Túnel listo: localhost:$Puerto -> base de Vende ($ip). Ctrl+C para cerrarlo."
ssh -N -L "${Puerto}:${ip}:5432" $Servidor
