# 🛒 E-commerce Graph Database - Neo4j

Sistema de e-commerce implementado com banco de dados de grafos Neo4j, demonstrando operações de inserção e consulta em um modelo de dados baseado em relacionamentos.

## 📊 Modelo de Dados

O sistema utiliza o seguinte modelo de grafo:

```
(Seller)--[:SELLS]-->(Product)
                          ^
                          |
              [:WISHLISTED]  [:INCLUDES]
                          |       |
                    (Customer)--[:PLACED]-->(Order)
```

### Nós (Nodes)

| Nó | Propriedades |
|----|--------------|
| **Seller** | id, company_name, tax_id, rating |
| **Product** | id, name, description, price, stock |
| **Customer** | id, full_name, document, email |
| **Order** | id, total_price, status, created_at |

### Relacionamentos (Edges)

| Relacionamento | Descrição |
|----------------|-----------|
| `(Seller)-[:SELLS]->(Product)` | Vendedor oferece produto |
| `(Customer)-[:PLACED]->(Order)` | Cliente fez pedido |
| `(Order)-[:INCLUDES]->(Product)` | Pedido contém produto |
| `(Customer)-[:WISHLISTED]->(Product)` | Cliente favoritou produto |

## 🚀 Como Executar

### Pré-requisitos

- Python 3.8+
- Neo4j Database (local ou cloud)
- Driver Python: `neo4j`

### Instalação

```bash
# Instalar dependências
pip install neo4j

# Configurar conexão (editar config.py)
URI = "bolt://localhost:7687"
USER = "neo4j"
PASSWORD = "sua_senha"
```

### Execução

```bash
python main.py
```

## 📁 Estrutura do Projeto

```
├── config.py        # Configurações de conexão
├── database.py      # Classe de conexão (Singleton)
├── models.py        # Modelos de dados (dataclasses)
├── repository.py    # Operações CRUD no grafo
├── main.py          # Programa principal
└── README.md        # Documentação
```

## 🔧 Funcionalidades

### Letra A - Operações de INSERT

- `insert_seller()` - Cadastra vendedores
- `insert_product()` - Cadastra produtos com relacionamento ao vendedor
- `insert_customer()` - Cadastra clientes
- `insert_order()` - Registra pedidos com relacionamentos
- `add_to_wishlist()` - Adiciona produtos aos favoritos

### Letra B - Operações de SEARCH

- `get_all_products_with_sellers()` - Lista produtos com info do vendedor
- `get_customer_orders()` - Histórico de compras
- `get_wishlisted_products()` - Produtos favoritados
- `get_seller_stats()` - Estatísticas por vendedor

## 📝 Exemplo de Output

```
==================================================
  INSERINDO DADOS (Letra A)
==================================================
[+] Vendedor: TechWorld Informática
[+] Produto: Notebook Gamer (R$ 6500.00)
[+] Cliente: Maria Silva
[+] Pedido: Notebook Gamer x1

==================================================
  CONSULTAS NO GRAFO (Letra B)
==================================================

>> Catálogo de Produtos
----------------------------------------
   Notebook Gamer - R$ 6500.00 | Vendedor: TechWorld Informática (4.7⭐)
   PlayStation 5 - R$ 4200.00 | Vendedor: GameZone Brasil (4.9⭐)
```

## 🛠 Tecnologias

- **Python 3** - Linguagem principal
- **Neo4j** - Banco de dados de grafos
- **Cypher** - Linguagem de consulta
- **Dataclasses** - Modelagem de dados

---

*Exercício 5 - Bancos de Dados Não Relacionais*