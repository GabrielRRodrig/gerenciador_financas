import sqlite3

def conectar():
    """Cria conexão com o banco de dados SQLite."""
    # O arquivo financas.db será criado automaticamente na pasta
    return sqlite3.connect('financas.db')

def criar_tabela():
    """Cria a tabela"""
    conn = conectar()
    cursor = conn.cursor()
    
    # Criamos a tabela com ID (chave primária), tipo, descrição, valor e data
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS transacoes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tipo TEXT NOT NULL,
            descricao TEXT NOT NULL,
            valor REAL NOT NULL,
            data TEXT NOT NULL
        )
    ''')
    
    conn.commit() # Salva as alterações
    conn.close()  # Fecha a conexão