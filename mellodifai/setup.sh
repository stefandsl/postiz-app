#!/usr/bin/env bash
# Avvio Postiz su Linux / Proxmox LXC con Docker
set -e
if [ ! -f .env ]; then
  cp .env.example .env
  sed -i "s/^JWT_SECRET=$/JWT_SECRET=$(openssl rand -hex 24)/; s/^POSTGRES_PASSWORD=$/POSTGRES_PASSWORD=$(openssl rand -hex 16)/" .env
  echo "Creato .env con segreti casuali. Inserisci le chiavi dei social e rilancia."
fi
docker compose up -d
echo "Postiz su ${POSTIZ_URL:-http://localhost:4007}"
