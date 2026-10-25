FROM mcr.microsoft.com/devcontainers/python:1-3.12-bookworm

# La imagen base trae el repositorio apt de Yarn, cuya firma ya no se puede verificar
# (NO_PUBKEY 62D54FD4003F6525): "apt-get update" falla y la instalación de Docker
# (feature docker-in-docker) se cae. El PMV no usa Yarn, así que se quita ese repositorio.
RUN rm -f /etc/apt/sources.list.d/yarn*.list /usr/share/keyrings/yarn*.gpg
