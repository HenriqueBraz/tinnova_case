import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from fastapi import HTTPException
from app.database.connection import Base
from app.services import vehicle_service
from app.schemas.vehicle_schemas import VeiculoPost, VeiculoPatch



@pytest.fixture
def db_session():
    engine = create_engine("sqlite:///:memory:")
    TestingSessionLocal = sessionmaker(bind=engine)
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


@pytest.fixture
def mock_dolar(monkeypatch):
    def fake_brl_to_usd(valor_brl):
        return valor_brl / 5
    monkeypatch.setattr(
        "app.integrations.dolar_api.brl_to_usd",
        fake_brl_to_usd
    )


def test_criar_veiculo_converte_preco(db_session, mock_dolar):
    data = VeiculoPost(
        marca="Toyota",
        ano=2022,
        cor="preto",
        placa="TEST123",
        preco_brl=100000
    )
    veiculo = vehicle_service.criar_veiculo(db_session, data)
    assert veiculo.preco_usd == 20000


def test_placa_duplicada(db_session, mock_dolar):
    data = VeiculoPost(
        marca="Toyota",
        ano=2022,
        cor="preto",
        placa="DUP123",
        preco_brl=100000
    )
    vehicle_service.criar_veiculo(db_session, data)
    with pytest.raises(HTTPException) as exc:
        vehicle_service.criar_veiculo(db_session, data)

    assert exc.value.status_code == 409


def test_buscar_id_inexistente(db_session):
    with pytest.raises(HTTPException) as exc:
        vehicle_service.buscar_por_id(db_session, 999)

    assert exc.value.status_code == 404


def test_filtros_service(db_session, mock_dolar):
    vehicle_service.criar_veiculo(db_session, VeiculoPost(
        marca="Toyota",
        ano=2022,
        cor="preto",
        placa="AAA111",
        preco_brl=100000
    ))
    vehicle_service.criar_veiculo(db_session, VeiculoPost(
        marca="Ford",
        ano=2020,
        cor="branco",
        placa="BBB222",
        preco_brl=80000
    ))
    filters = type("obj", (), {
        "marca": "Toyota",
        "ano": None,
        "cor": None,
        "minPreco": None,
        "maxPreco": None,
        "page": 1,
        "limit": 10
    })()
    result = vehicle_service.listar_veiculos(db_session, filters)
    assert len(result) == 1
    assert result[0].marca == "Toyota"


def test_patch_converte_preco(db_session, mock_dolar):
    data = VeiculoPost(
        marca="Toyota",
        ano=2022,
        cor="preto",
        placa="PATCH123",
        preco_brl=100000
    )

    veiculo = vehicle_service.criar_veiculo(db_session, data)
    patch_data = VeiculoPatch(preco_brl=50000)
    atualizado = vehicle_service.atualizar_veiculo_parcial(
        db_session, veiculo.id, patch_data
    )
    assert atualizado.preco_usd == 10000