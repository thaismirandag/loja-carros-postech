# Loja de Carros — API de revenda de veículos

API REST para uma plataforma de revenda de veículos automotores. Possui endpoints para cadastrar, editar, vender e listar veículos. Um processador de pagamento externo confirma ou cancela a compra via webhook.

A documentação interativa está em `/docs` (Swagger/OpenAPI).

## Como foi implementado

O código segue **Clean Architecture** e **SOLID**:

| Camada | Pasta | Responsabilidade |
|---|---|---|
| Domínio | `app/domain` | Entidades, regras de negócio e contratos de repositório |
| Aplicação | `app/application` | Casos de uso (um por operação) |
| Infraestrutura | `app/infrastructure` | PostgreSQL, SQLAlchemy, Alembic |
| Apresentação | `app/presentation` | FastAPI, schemas e rotas |


### Modelagem

Um veículo passa por:

`disponivel` → `reservado` → `vendido`

Se o pagamento for cancelado, volta para `disponivel`.

- Só é possível editar ou vender um veículo **disponível**.
- A venda gera um `codigo_pagamento` e reserva o veículo (ele some da listagem à venda).
- O webhook `pago` confirma a venda; `cancelado` devolve o veículo ao estoque.
- Listagens à venda e vendidos vêm ordenadas pelo preço, do mais barato para o mais caro.

### Endpoints

| Método | Caminho | Descrição |
|---|---|---|
| `POST` | `/veiculos` | Cadastrar veículo |
| `PUT` | `/veiculos/{id}` | Editar veículo disponível |
| `GET` | `/veiculos/{id}` | Buscar por ID |
| `GET` | `/veiculos/a-venda` | Listar à venda (preço crescente) |
| `GET` | `/veiculos/vendidos` | Listar vendidos (preço crescente) |
| `POST` | `/veiculos/{id}/venda` | Efetuar venda (CPF + data) |
| `POST` | `/webhooks/pagamento` | Confirmar (`pago`) ou cancelar pagamento |
| `GET` | `/health` | Health check |

## Requisitos

- Python 3.11+
- Docker e Docker Compose
- (Opcional) cluster Kubernetes / Minikube

## Como usar localmente

Com um comando sobe API e PostgreSQL. O container aplica as migrations sozinho:

```bash
docker compose up --build
```

A API fica em http://localhost:8000/docs.

### Rodar a API fora do container

```bash
cp .env.example .env
docker compose up -d postgres

python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
alembic upgrade head
uvicorn app.main:app --reload
```

- Swagger: http://localhost:8000/docs
- OpenAPI: http://localhost:8000/openapi.json
- Health: http://localhost:8000/health

## Como testar

Os testes não precisam do PostgreSQL: usam repositórios fake injetados nas rotas.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest
```

A API fica em http://localhost:8000. O container aplica as migrations sozinho na subida.


## Kubernetes

Manifests em `k8s/`: **Deployment**, **ConfigMap**, **Secret** e **Service** para a API e para o PostgreSQL.

```bash
minikube start
docker build -t loja-carros-api:latest .
minikube image load loja-carros-api:latest
kubectl apply -k k8s/
kubectl -n loja-carros get pods,svc
```

Espere os pods ficarem `Running` e `Ready`. Depois abra a API:

```bash
minikube service api -n loja-carros
```

## Variáveis de ambiente

`DATABASE_URL` — conexão async com PostgreSQL: `postgresql+asyncpg://loja:loja@localhost:5434/loja_carros`

Copie `.env.example` para `.env` no desenvolvimento local. No Compose e no Kubernetes a URL aponta para o serviço `postgres`.
