# API de Veículos

Este projeto foi desenvolvido como parte de um desafio técnico.
A ideia é disponibilizar uma API REST para gerenciamento de veículos, com controle de acesso, filtros e testes automatizados.

---

## Tecnologias utilizadas

- Python 3.11+
- FastAPI
- SQLAlchemy
- SQLite
- Redis
- Pytest

---

## Funcionalidades

- Cadastro, atualização e remoção de veículos
- Consulta com filtros (marca, ano, cor e faixa de preço)
- Paginação e ordenação
- Relatório de veículos por marca
- Autenticação com JWT
- Controle de acesso por perfil (USER e ADMIN)
- Conversão de preço (BRL → USD) com cache em Redis
- Testes automatizados

---

## Autenticação

Usuários disponíveis para teste:

ADMIN
username: admin
password: admin123

USER
username: user
password: user123

---

## Como executar o projeto

1. Clonar o repositório

git clone <url-do-repositorio>
cd <nome-do-projeto>

2. Criar ambiente virtual

python -m venv .venv
.venv\Scripts\activate

3. Instalar dependências

pip install -r requirements.txt

4. Subir o Redis

docker run -p 6379:6379 redis

5. Rodar a aplicação

uvicorn app.main:app --reload

Acesse:
http://localhost:8000/docs

---

## Executando os testes

pytest -v

---

## Endpoints principais

POST /auth/token 

GET /veiculos

GET /veiculos/{id}

POST /veiculos

PUT /veiculos/{id}

PATCH /veiculos/{id}

DELETE /veiculos/{id}

GET /veiculos/relatorios/por-marca

---

## Observações

- O preço dos veículos é armazenado em USD
- A conversão utiliza APIs externas com fallback
- O valor do dólar é cacheado com Redis
- Exclusão de veículos é feita via soft delete

---

## Considerações finais

O foco foi manter o código organizado, com separação de responsabilidades (router, service e repository), além de garantir cobertura de testes e boas práticas de API REST.
