"""
Módulo de conexão com banco de dados Neo4j.
Implementa o padrão Singleton para gerenciar a conexão.
"""

from neo4j import GraphDatabase
from contextlib import contextmanager
import config


class Neo4jConnection:
    """
    Classe responsável pela conexão com o Neo4j.
    Utiliza context manager para garantir fechamento correto.
    """
    
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._driver = None
        return cls._instance
    
    def connect(self):
        """Estabelece conexão com o banco."""
        if self._driver is None:
            self._driver = GraphDatabase.driver(
                config.URI,
                auth=(config.USER, config.PASSWORD)
            )
        return self
    
    def disconnect(self):
        """Encerra a conexão com o banco."""
        if self._driver:
            self._driver.close()
            self._driver = None
    
    @contextmanager
    def session(self):
        """Context manager para sessões do Neo4j."""
        session = self._driver.session()
        try:
            yield session
        finally:
            session.close()
    
    def run_query(self, cypher: str, params: dict = None) -> list:
        """
        Executa uma query Cypher e retorna os resultados.
        
        Args:
            cypher: Query em linguagem Cypher
            params: Dicionário com parâmetros da query
            
        Returns:
            Lista de dicionários com os resultados
        """
        with self.session() as s:
            result = s.run(cypher, params or {})
            return [dict(record) for record in result]
    
    def run_write(self, cypher: str, params: dict = None):
        """Executa uma query de escrita (CREATE, MERGE, DELETE)."""
        with self.session() as s:
            s.run(cypher, params or {})


# Instância global do banco
db = Neo4jConnection()