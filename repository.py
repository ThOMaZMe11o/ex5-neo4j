"""
Repositório para operações CRUD no Neo4j.
Implementa as operações de INSERT e SEARCH solicitadas.
"""

from database import db
from models import Seller, Product, Customer, Order
from typing import List, Dict, Any


class EcommerceRepository:
    """Repositório central para operações no grafo."""
    
    # ==========================================
    # OPERAÇÕES DE INSERÇÃO (Letra A)
    # ==========================================
    
    def insert_seller(self, seller: Seller) -> None:
        """Insere um novo vendedor no grafo."""
        cypher = """
            CREATE (s:Seller {
                id: $id,
                company_name: $company_name,
                tax_id: $tax_id,
                rating: $rating
            })
        """
        db.run_write(cypher, seller.to_dict())
    
    def insert_product(self, product: Product) -> None:
        """
        Insere um produto e cria relacionamento com vendedor.
        Relacionamento: (Seller)-[:SELLS]->(Product)
        """
        cypher = """
            MATCH (s:Seller {tax_id: $seller_tax_id})
            CREATE (p:Product {
                id: $id,
                name: $name,
                description: $description,
                price: $price,
                stock: $stock
            })
            CREATE (s)-[:SELLS]->(p)
        """
        params = {**product.to_dict(), "seller_tax_id": product.seller_tax_id}
        db.run_write(cypher, params)
    
    def insert_customer(self, customer: Customer) -> None:
        """Insere um novo cliente no grafo."""
        cypher = """
            CREATE (c:Customer {
                id: $id,
                full_name: $full_name,
                document: $document,
                email: $email
            })
        """
        db.run_write(cypher, customer.to_dict())
    
    def insert_order(self, order: Order) -> None:
        """
        Cria um pedido conectando cliente e produto.
        Relacionamentos:
            (Customer)-[:PLACED]->(Order)
            (Order)-[:INCLUDES {quantity}]->(Product)
        """
        cypher = """
            MATCH (c:Customer {email: $customer_email})
            MATCH (p:Product {name: $product_name})
            CREATE (o:Order {
                id: $id,
                total_price: $total_price,
                status: $status,
                created_at: $created_at
            })
            CREATE (c)-[:PLACED]->(o)
            CREATE (o)-[:INCLUDES {quantity: $quantity}]->(p)
        """
        params = {
            **order.to_dict(),
            "customer_email": order.customer_email,
            "product_name": order.product_name,
            "quantity": order.quantity
        }
        db.run_write(cypher, params)
    
    def add_to_wishlist(self, customer_email: str, product_name: str) -> None:
        """
        Adiciona produto à lista de desejos do cliente.
        Relacionamento: (Customer)-[:WISHLISTED]->(Product)
        """
        cypher = """
            MATCH (c:Customer {email: $email})
            MATCH (p:Product {name: $product_name})
            MERGE (c)-[:WISHLISTED {added_at: date()}]->(p)
        """
        db.run_write(cypher, {"email": customer_email, "product_name": product_name})
    
    # ==========================================
    # OPERAÇÕES DE BUSCA (Letra B)
    # ==========================================
    
    def get_all_products_with_sellers(self) -> List[Dict[str, Any]]:
        """Retorna todos os produtos com informações do vendedor."""
        cypher = """
            MATCH (s:Seller)-[:SELLS]->(p:Product)
            RETURN 
                p.name AS product,
                p.price AS price,
                p.stock AS stock,
                s.company_name AS seller,
                s.rating AS seller_rating
            ORDER BY p.price DESC
        """
        return db.run_query(cypher)
    
    def get_customer_orders(self, customer_email: str = None) -> List[Dict[str, Any]]:
        """
        Retorna histórico de pedidos.
        Se email não fornecido, retorna todos os pedidos.
        """
        if customer_email:
            cypher = """
                MATCH (c:Customer {email: $email})-[:PLACED]->(o:Order)-[i:INCLUDES]->(p:Product)
                RETURN 
                    c.full_name AS customer,
                    o.total_price AS total,
                    o.status AS status,
                    p.name AS product,
                    i.quantity AS qty
            """
            return db.run_query(cypher, {"email": customer_email})
        else:
            cypher = """
                MATCH (c:Customer)-[:PLACED]->(o:Order)-[i:INCLUDES]->(p:Product)
                RETURN 
                    c.full_name AS customer,
                    o.total_price AS total,
                    o.status AS status,
                    p.name AS product,
                    i.quantity AS qty
                ORDER BY c.full_name
            """
            return db.run_query(cypher)
    
    def get_wishlisted_products(self) -> List[Dict[str, Any]]:
        """Retorna produtos na lista de desejos de cada cliente."""
        cypher = """
            MATCH (c:Customer)-[:WISHLISTED]->(p:Product)
            RETURN 
                c.full_name AS customer,
                c.email AS email,
                p.name AS product,
                p.price AS price
            ORDER BY c.full_name
        """
        return db.run_query(cypher)
    
    def get_seller_stats(self) -> List[Dict[str, Any]]:
        """Retorna estatísticas de vendas por vendedor."""
        cypher = """
            MATCH (s:Seller)-[:SELLS]->(p:Product)
            OPTIONAL MATCH (p)<-[:INCLUDES]-(o:Order)
            RETURN 
                s.company_name AS seller,
                s.rating AS rating,
                count(DISTINCT p) AS total_products,
                count(o) AS total_sales
            ORDER BY total_sales DESC
        """
        return db.run_query(cypher)
    
    # ==========================================
    # UTILITÁRIOS
    # ==========================================
    
    def clear_database(self) -> None:
        """Remove todos os nós e relacionamentos do banco."""
        db.run_write("MATCH (n) DETACH DELETE n")
    
    def get_graph_summary(self) -> Dict[str, int]:
        """Retorna contagem de cada tipo de nó."""
        cypher = """
            MATCH (n)
            RETURN labels(n)[0] AS type, count(n) AS count
        """
        results = db.run_query(cypher)
        return {r["type"]: r["count"] for r in results}
