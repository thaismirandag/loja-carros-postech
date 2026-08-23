#!/bin/sh
set -e

echo "Aguardando o banco e aplicando migrations..."
i=1
while [ "$i" -le 20 ]; do
  if alembic upgrade head; then
    break
  fi
  echo "Banco ainda não disponível, tentando de novo ($i/20)..."
  i=$((i + 1))
  sleep 3
done

if [ "$i" -gt 20 ]; then
  echo "Não foi possível aplicar as migrations."
  exit 1
fi

echo "Iniciando API..."
exec uvicorn app.main:app --host 0.0.0.0 --port 8000
