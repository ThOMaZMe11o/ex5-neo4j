"""
Modelos de dados do sistema de e-commerce.
Cada classe representa um nó no grafo Neo4j.
"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional
import uuid


def generate_id() -> str:
    """Gera um ID único para entidades."""
    return str(uuid.uuid4())[:8]


@dataclass
class Seller:
    """Representa um vendedor/loja."""
    company_name: str
    tax_id: str  # CNPJ
    rating: float
    id: str = field(default_factory=generate_id)
    
    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "company_name": self.company_name,
            "tax_id": self.tax_id,
            "rating": self.rating
        }


@dataclass
class Product:
    """Representa um produto à venda."""
    name: str
    description: str
    price: float
    stock: int
    seller_tax_id: str
    id: str = field(default_factory=generate_id)
    
    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "price": self.price,
            "stock": self.stock
        }


@dataclass
class Customer:
    """Representa um cliente/usuário."""
    full_name: str
    document: str  # CPF
    email: str
    id: str = field(default_factory=generate_id)
    
    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "full_name": self.full_name,
            "document": self.document,
            "email": self.email
        }


@dataclass
class Order:
    """Representa uma compra/pedido."""
    customer_email: str
    product_name: str
    quantity: int
    total_price: float
    status: str = "COMPLETED"
    id: str = field(default_factory=generate_id)
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())
    
    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "total_price": self.total_price,
            "status": self.status,
            "created_at": self.created_at
        }
