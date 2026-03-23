from database import conectar
from datetime import datetime

def adicionar_transacao(tipo, descricao, valor):
    conn = conectar()
    cursor = conn.cursor()
    # Pega a data e hora exata do momento do registro
    data_atual = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # O uso das interrogações (?) evita ataques de SQL Injection!
    cursor.execute('''
        INSERT INTO transacoes (tipo, descricao, valor, data)
        VALUES (?, ?, ?, ?)
    ''', (tipo, descricao, valor, data_atual))
    
    conn.commit()
    conn.close()

def ver_transacoes():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM transacoes')
    linhas = cursor.fetchall() # Pega todos os resultados
    conn.close()
    return linhas

def deletar_transacao(id_transacao):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM transacoes WHERE id = ?', (id_transacao,))
    conn.commit()
    conn.close()

def calcular_saldo():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute('SELECT tipo, valor FROM transacoes')
    transacoes = cursor.fetchall()
    conn.close()
    
    saldo = 0.0
    for tipo, valor in transacoes:
        if tipo == 'Receita':
            saldo += valor
        elif tipo == 'Despesa':
            saldo -= valor
            
    return saldo