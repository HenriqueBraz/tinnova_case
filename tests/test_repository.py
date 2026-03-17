import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.database.connection import Base
from app.repositories import vehicle_repository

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


def test_criar_e_buscar_por_placa(db_session):
    data = {
        "marca": "Toyota",
        "ano": 2022,
        "cor": "preto",
        "placa": "ABC1234",
        "preco_usd": 20000,
        "status": "ativo"
    }
    vehicle_repository.criar_veiculo(db_session, data)
    result = vehicle_repository.buscar_por_placa(db_session, "ABC1234")
    assert result is not None
    assert result.placa == "ABC1234"


import pytest
from sqlalchemy.exc import IntegrityError


def test_placa_unica(db_session):
    data = {
        "marca": "Toyota",
        "ano": 2022,
        "cor": "preto",
        "placa": "DUPLICADA",
        "preco_usd": 20000,
        "status": "ativo"
    }
    vehicle_repository.criar_veiculo(db_session, data)
    with pytest.raises(IntegrityError):
        vehicle_repository.criar_veiculo(db_session, data)


def test_buscar_por_id(db_session):
    data = {
        "marca": "Ford",
        "ano": 2020,
        "cor": "branco",
        "placa": "ID123",
        "preco_usd": 15000,
        "status": "ativo"
    }
    veiculo = vehicle_repository.criar_veiculo(db_session, data)
    result = vehicle_repository.buscar_por_id(db_session, veiculo.id)
    assert result is not None
    assert result.id == veiculo.id


def test_soft_delete(db_session):
    data = {
        "marca": "Ford",
        "ano": 2020,
        "cor": "branco",
        "placa": "DEL123",
        "preco_usd": 15000,
        "status": "ativo"
    }
    veiculo = vehicle_repository.criar_veiculo(db_session, data)
    vehicle_repository.soft_delete(db_session, veiculo)
    result = vehicle_repository.buscar_por_id(db_session, veiculo.id)
    assert result is None

def test_filtros(db_session):
    vehicle_repository.criar_veiculo(db_session, {
        "marca": "Toyota",
        "ano": 2022,
        "cor": "preto",
        "placa": "AAA111",
        "preco_usd": 20000,
        "status": "ativo"
    })
    vehicle_repository.criar_veiculo(db_session, {
        "marca": "Ford",
        "ano": 2020,
        "cor": "branco",
        "placa": "BBB222",
        "preco_usd": 15000,
        "status": "ativo"
    })
    filters = type("obj", (), {
        "marca": "Toyota",
        "ano": None,
        "cor": None,
        "minPreco": None,
        "maxPreco": None,
        "page": 1,
        "limit": 10
    })()
    result = vehicle_repository.buscar_com_filtros(db_session, filters)
    assert len(result) == 1
    assert result[0].marca == "Toyota"


def test_relatorio_por_marca(db_session):
    vehicle_repository.criar_veiculo(db_session, {
        "marca": "Toyota",
        "ano": 2022,
        "cor": "preto",
        "placa": "REL1",
        "preco_usd": 20000,
        "status": "ativo"
    })
    vehicle_repository.criar_veiculo(db_session, {
        "marca": "Toyota",
        "ano": 2021,
        "cor": "branco",
        "placa": "REL2",
        "preco_usd": 18000,
        "status": "ativo"
    })
    result = vehicle_repository.relatorio_por_marca(db_session)
    assert len(result) > 0

