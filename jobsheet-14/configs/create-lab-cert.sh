#!/usr/bin/env bash
set -euo pipefail
DOMAIN="${1:-vvn.lab.local}"
mkdir -p certs
openssl req -x509 -newkey rsa:3072 -nodes -days 30 -keyout certs/lab.key -out certs/lab.crt -subj "/CN=$DOMAIN" -addext "subjectAltName=DNS:$DOMAIN,DNS:localhost,IP:127.0.0.1"
chmod 600 certs/lab.key
openssl x509 -in certs/lab.crt -noout -subject -issuer -dates -fingerprint -sha256
