#!/usr/bin/env python3
"""
Sistema de E-commerce com Neo4j
Exercício 5 - Bancos de Dados Não Relacionais

Este módulo demonstra operações de INSERT e SEARCH em um grafo Neo4j
modelando um sistema de e-commerce com vendedores, produtos, clientes e pedidos.
"""

from database import db
from repository import EcommerceRepository
from models import Seller, Product, Customer, Order


def print_header(text: str) -> None:
    """Imprime um cabeçalho formatado."""
    print(f"\n{'='*50}")
    print(f"  {text}")
    print('='*50)


def print_results(title: str, data: list, formatter: callable = None) -> None:
    """Imprime resultados de uma consulta de forma formatada."""
    print(f"\n>> {title}")
    print("-" * 40)
    
    if not data:
        print("   Nenhum resultado encontrado.")
        return
    
    for item in data:
        if formatter:
            print(f"   {formatter(item)}")
        else:
            print(f"   {item}")


def seed_database(repo: EcommerceRepository) -> None:
    """
    Popula o banco com dados de exemplo.
    Demonstra as operações de INSERT (Letra A).
    """
    print_header("INSERINDO DADOS (Letra A)")
    
    # Criando vendedores
    sellers = [
        Seller("TechWorld Informática", "12.345.678/0001-90", 4.7),
        Seller("GameZone Brasil", "98.765.432/0001-10", 4.9),
    ]
    
    for s in sellers:
        print(f"[+] Vendedor: {s.company_name}")
        repo.insert_seller(s)
    
    # Criando produtos
    products = [
        Product("Notebook Gamer", "RTX 4060, 16GB RAM", 6500.00, 8, sellers[0].tax_id),
        Product("Monitor 27pol", "144Hz, IPS, 1ms", 1800.00, 15, sellers[0].tax_id),
        Product("PlayStation 5", "825GB SSD", 4200.00, 3, sellers[1].tax_id),
        Product("Controle DualSense", "Branco Original", 450.00, 20, sellers[1].tax_id),
    ]
    
    for p in products:
        print(f"[+] Produto: {p.name} (R$ {p.price:.2f})")
        repo.insert_product(p)
    
    # Criando clientes
    customers = [
        Customer("Maria Silva", "111.222.333-44", "maria@gmail.com"),
        Customer("João Santos", "555.666.777-88", "joao@outlook.com"),
    ]
    
    for c in customers:
        print(f"[+] Cliente: {c.full_name}")
        repo.insert_customer(c)
    
    # Criando pedidos
    orders = [
        Order("maria@gmail.com", "Notebook Gamer", 1, 6500.00),
        Order("maria@gmail.com", "Monitor 27pol", 2, 3600.00),
        Order("joao@outlook.com", "PlayStation 5", 1, 4200.00),
    ]
    
    for o in orders:
        print(f"[+] Pedido: {o.product_name} x{o.quantity}")
        repo.insert_order(o)
    
    # Adicionando favoritos
    print(f"[+] Favorito: Maria -> Controle DualSense")
    repo.add_to_wishlist("maria@gmail.com", "Controle DualSense")
    
    print(f"[+] Favorito: João -> Monitor 27pol")
    repo.add_to_wishlist("joao@outlook.com", "Monitor 27pol")


def run_searches(repo: EcommerceRepository) -> None:
    """
    Executa consultas no grafo.
    Demonstra as operações de SEARCH (Letra B).
    """
    print_header("CONSULTAS NO GRAFO (Letra B)")
    
    # 1. Produtos e vendedores
    results = repo.get_all_products_with_sellers()
    print_results(
        "Catálogo de Produtos",
        results,
        lambda r: f"{r['product']} - R$ {r['price']:.2f} | Vendedor: {r['seller']} ({r['seller_rating']}⭐)"
    )
    
    # 2. Histórico de pedidos
    results = repo.get_customer_orders()
    print_results(
        "Histórico de Pedidos",
        results,
        lambda r: f"{r['customer']} comprou {r['qty']}x {r['product']} = R$ {r['total']:.2f}"
    )
    
    # 3. Lista de desejos
    results = repo.get_wishlisted_products()
    print_results(
        "Lista de Desejos",
        results,
        lambda r: f"{r['customer']} quer: {r['product']} (R$ {r['price']:.2f})"
    )
    
    # 4. Estatísticas por vendedor
    results = repo.get_seller_stats()
    print_results(
        "Estatísticas de Vendedores",
        results,
        lambda r: f"{r['seller']}: {r['total_products']} produtos, {r['total_sales']} vendas"
    )
    
    # Resumo do grafo
    summary = repo.get_graph_summary()
    print(f"\n>> Resumo do Grafo: {summary}")


def main():
    """Função principal do programa."""
    try:
        # Conecta ao banco
        db.connect()
        print("[OK] Conectado ao Neo4j")
        
        # Inicializa repositório
        repo = EcommerceRepository()
        
        # Limpa dados anteriores
        print("[...] Limpando banco de dados")
        repo.clear_database()
        
        # Executa demonstração
        seed_database(repo)
        run_searches(repo)
        
    except Exception as err:
        print(f"\n[ERRO] {type(err).__name__}: {err}")
        
    finally:
        db.disconnect()
        print("\n[OK] Conexão encerrada")


if __name__ == "__main__":
    main()