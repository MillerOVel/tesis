# Despliegue del PMV en un servidor (VPS)

Guía para dejar la plataforma disponible todo el día en un servidor propio, con HTTPS. El
servidor de la tesis es un Contabo Cloud VPS 6 (6 vCPU, 12 GB de RAM, 200 GB SSD,
Ubuntu 24.04, región Unión Europea; US$ 9.00 al mes, contratado el 25 de octubre de 2026).
La aplicación usa unos 2.4 GB de RAM; cualquier servidor con 4 GB o más sirve.

Los comandos marcados como **(laptop)** se ejecutan en PowerShell en tu computadora; el resto,
en el servidor después de conectarte por SSH. Donde aparece `IP_DEL_SERVIDOR`, usa la IP que
te envió el proveedor.

## 1. Clave SSH (laptop)

Si aún no tienes una clave:

```powershell
ssh-keygen -t ed25519 -C "vende-vps"
```

Copia la clave **pública** al servidor (pide la contraseña de root una sola vez):

```powershell
type $env:USERPROFILE\.ssh\id_ed25519.pub | ssh root@IP_DEL_SERVIDOR "mkdir -p ~/.ssh && cat >> ~/.ssh/authorized_keys && chmod 700 ~/.ssh && chmod 600 ~/.ssh/authorized_keys"
```

Comprueba que ya entras sin contraseña:

```powershell
ssh root@IP_DEL_SERVIDOR
```

## 2. Preparación del servidor (como root)

Actualizar el sistema y crear el usuario `vende`, que es el que administrará la aplicación:

```bash
apt update && apt -y upgrade
adduser --gecos "" vende            # pide una contraseña: la usarás para sudo
usermod -aG sudo vende
mkdir -p /home/vende/.ssh
cp ~/.ssh/authorized_keys /home/vende/.ssh/
chown -R vende:vende /home/vende/.ssh
chmod 700 /home/vende/.ssh && chmod 600 /home/vende/.ssh/authorized_keys
```

Cortafuegos: solo SSH y la web (HTTP para obtener el certificado, HTTPS para el tráfico):

```bash
ufw allow OpenSSH
ufw allow 80/tcp
ufw allow 443/tcp
ufw allow 443/udp
ufw --force enable
```

Instalar Docker (script oficial de Docker) y permitir que `vende` lo use:

```bash
curl -fsSL https://get.docker.com | sh
usermod -aG docker vende
```

En **otra** ventana de PowerShell, confirma que entras como `vende` **(laptop)**:

```powershell
ssh vende@IP_DEL_SERVIDOR
```

Solo si eso funcionó, desactiva el acceso de root y por contraseña (de vuelta en la sesión de
root):

```bash
printf 'PermitRootLogin no\nPasswordAuthentication no\n' > /etc/ssh/sshd_config.d/99-vende.conf
systemctl restart ssh
```

A partir de aquí todo se hace como `vende`.

## 3. Acceso al repositorio (privado)

El servidor usa una *deploy key*: una clave que solo puede leer este repositorio.

```bash
ssh-keygen -t ed25519 -f ~/.ssh/deploy_tesis -N "" -C "vps-vende"
printf 'Host github.com\n  IdentityFile ~/.ssh/deploy_tesis\n  IdentitiesOnly yes\n' >> ~/.ssh/config
cat ~/.ssh/deploy_tesis.pub
```

Agrega esa clave pública en GitHub: repositorio → *Settings → Deploy keys → Add deploy key*
(sin marcar *Allow write access*). Desde la laptop también se puede con
`gh repo deploy-key add archivo.pub -R MillerOVel/tesis -t vps-vende`. Luego:

```bash
git clone git@github.com:MillerOVel/tesis.git ~/tesis
cd ~/tesis
```

## 4. Dominio y secretos

**Dominio.** Sin dominio propio se puede usar uno gratuito que apunta a la IP, por ejemplo
`vende.203-0-113-10.sslip.io` para la IP 203.0.113.10 (los puntos de la IP se cambian por
guiones). Con dominio propio, crea un registro `A` que apunte a la IP del servidor. En ambos
casos, comprueba que responde con la IP correcta:

```bash
getent hosts TU_DOMINIO
```

**Secretos.** Crea el `.env` (no se sube al repositorio):

```bash
cp .env.example .env
openssl rand -hex 24      # genera una contraseña para POSTGRES_CLAVE
nano .env
chmod 600 .env
```

Completa en el `.env`:

| Variable | Valor |
|---|---|
| `GEMINI_API_KEY` | tu clave de la API de Gemini |
| `VENDE_DEMO_CLAVE` | contraseña del usuario `moda-demo` (mínimo 8 caracteres) |
| `POSTGRES_CLAVE` | la que generó `openssl rand -hex 24` |
| `DOMINIO` | el dominio del paso anterior, sin `https://` |
| `TELEGRAM_BOT_TOKEN` | opcional; el bot responde desde un solo lugar a la vez, así que no lo levantes también en Codespaces con el mismo token |

## 5. Levantar la aplicación

Para no escribir los dos archivos de Compose cada vez:

```bash
echo "alias dc='docker compose -f docker-compose.yml -f docker-compose.prod.yml'" >> ~/.bashrc
source ~/.bashrc
```

Primera vez (construye la imagen y descarga E5 y CLIP; tarda varios minutos):

```bash
dc up -d --build
dc ps                                            # app y db deben quedar "healthy"
dc exec app python -m scripts.cargar_demo        # catálogo de demostración
```

Abre en el navegador:

- `https://TU_DOMINIO/salud` → debe responder.
- `https://TU_DOMINIO/panel` → usuario `moda-demo` y la contraseña de `VENDE_DEMO_CLAVE`.
- `https://TU_DOMINIO/chat/moda-demo` → chat del cliente, para compartir.

Si el navegador no carga por HTTPS, revisa los registros de Caddy (`dc logs caddy`): el
dominio debe apuntar a la IP y los puertos 80 y 443 deben estar abiertos.

## 6. Respaldos diarios de la base de datos

```bash
chmod +x ~/tesis/despliegue/respaldo.sh
~/tesis/despliegue/respaldo.sh                   # prueba manual
crontab -e
```

En `crontab -e`, agrega la línea (todos los días a las 03:30 del servidor):

```
30 3 * * * /home/vende/tesis/despliegue/respaldo.sh >> /home/vende/respaldos/respaldo.log 2>&1
```

Se guardan en `~/respaldos` los últimos 14 volcados. Para copiar uno a la laptop **(laptop)**:

```powershell
scp vende@IP_DEL_SERVIDOR:~/respaldos/ARCHIVO.sql.gz .
```

Restaurar un volcado (reemplaza los datos actuales):

```bash
gunzip -c ~/respaldos/ARCHIVO.sql.gz | dc exec -T db psql -U vende vende
```

## 7. Operación diaria

| Tarea | Comando |
|---|---|
| Estado de los servicios | `dc ps` |
| Registros de la aplicación | `dc logs -f app` |
| Registros del bot | `dc logs -f telegram` |
| Memoria y disco | `free -h` y `df -h` |
| Actualizar a la última versión de `main` | `cd ~/tesis && git pull && dc up -d --build` |
| Reiniciar todo | `dc restart` |
| Detener todo | `dc down` (los datos quedan en los volúmenes) |

Ubuntu instala solo las actualizaciones de seguridad (`unattended-upgrades`). Conviene
reiniciar el servidor de vez en cuando (`sudo reboot`); los servicios vuelven a arrancar solos.

## 8. Costo y cierre

El costo mensual del servidor está en `config/evaluacion.yaml` (`infraestructura_pen_mes`) y
entra al costo por conversación (D1.5). Si cambia el plan o el tipo de cambio, actualízalo
con su fecha y fuente.

El contrato de Contabo se renueva cada mes. Al terminar la evaluación, descarga un último
respaldo y cancela el servidor desde el panel de Contabo antes de la renovación.
