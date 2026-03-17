import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


@pytest.fixture(autouse=True)
def mock_dolar(monkeypatch):
    def fake_brl_to_usd(valor_brl):
        return valor_brl / 5
    monkeypatch.setattr(
        "app.integrations.dolar_api.brl_to_usd",
        fake_brl_to_usd
    )


def test_sem_token():
    response = client.get("/veiculos")
    assert response.status_code == 401
    assert "detail" in response.json()


def test_login():
    response = client.post(
        "/auth/token",
        data={"username": "admin", "password": "admin123"}
    )
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"


def test_user_sem_permissao():

    login = client.post(
        "/auth/token",
        data={"username": "user", "password": "user123"}
    )
    token = login.json()["access_token"]
    response = client.post(
        "/veiculos",
        headers={"Authorization": f"Bearer {token}"},
        json={
            "marca": "Toyota",
            "ano": 2022,
            "cor": "preto",
            "placa": "ZZZ9999",
            "preco_brl": 100000
        }
    )
    assert response.status_code == 403
    assert "detail" in response.json()


def test_placa_duplicada_controller():

    login = client.post(
        "/auth/token",
        data={"username": "admin", "password": "admin123"}
    )
    token = login.json()["access_token"]
    payload = {
        "marca": "Toyota",
        "ano": 2022,
        "cor": "preto",
        "placa": "DUPLICADA",
        "preco_brl": 100000
    }
    client.post(
        "/veiculos",
        headers={"Authorization": f"Bearer {token}"},
        json=payload
    )
    response = client.post(
        "/veiculos",
        headers={"Authorization": f"Bearer {token}"},
        json=payload
    )
    assert response.status_code == 409
    assert "detail" in response.json()


def test_fluxo_completo():
    login = client.post(
        "/auth/token",
        data={"username": "admin", "password": "admin123"}
    )
    token = login.json()["access_token"]
    response = client.post(
        "/veiculos",
        headers={"Authorization": f"Bearer {token}"},
        json={
            "marca": "Toyota",
            "ano": 2022,
            "cor": "preto",
            "placa": "TEST456",
            "preco_brl": 100000
        }
    )
    assert response.status_code == 201
    data = response.json()
    assert data["marca"] == "Toyota"
    assert "id" in data
    assert "preco_usd" in data
    response = client.get(
        "/veiculos",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200
    assert isinstance(response.json(), list)