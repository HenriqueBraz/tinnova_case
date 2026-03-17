from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict


class VeiculoBase(BaseModel):
    marca: str
    ano: int
    cor: str
    placa: str


class VeiculoPost(VeiculoBase):
    preco_brl: float

class VeiculoPut(VeiculoBase):
    preco_brl: float

class VeiculoPatch(BaseModel):
    marca: Optional[str] = None
    ano: Optional[int] = None
    cor: Optional[str] = None
    preco_usd: Optional[float] = None
    placa: Optional[str] = None
    preco_brl: Optional[float] = None


class VeiculoGet(VeiculoBase):
    id: int
    preco_usd: float
    status: str
    created_at: datetime
    updated_at: datetime
    model_config = ConfigDict(from_attributes=True)


class VeiculoGetFilter(BaseModel):
    marca: Optional[str] = None
    ano: Optional[int] = None
    cor: Optional[str] = None
    minPreco: Optional[float] = None
    maxPreco: Optional[float] = None
    page: int = 1
    limit: int = 10
    sort: Optional[str] = None

class VeiculoGetRelatorio(BaseModel):
    marca: str
    quantidade: int


