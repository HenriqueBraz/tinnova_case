import datetime
from sqlalchemy import Column, Integer, String, Enum, Float, DateTime
from app.database.connection import Base


class Veiculo(Base):
    __tablename__ = "Veiculos"

    id = Column(Integer, primary_key=True, index=True)
    marca = Column(String,nullable=False, index=True)
    ano = Column(Integer, nullable=False)
    cor = Column(String, nullable=False)
    preco_usd = Column(Float, nullable=False, index=True)
    placa = Column(String, unique=True, nullable=False)
    created_at = Column(DateTime, default=lambda: datetime.datetime.now(datetime.UTC))
    updated_at = Column(DateTime, default=lambda: datetime.datetime.now(datetime.UTC),
                        onupdate=lambda: datetime.datetime.now(datetime.UTC))
    status = Column(Enum("ativo", "inativo"), default="ativo", nullable=False)