# Gerenciador de Finanças Pessoais

Um aplicativo de linha de comando (CLI) desenvolvido em Python para controle financeiro pessoal. Este projeto permite registrar receitas, despesas e acompanhar o saldo atual, armazenando todos os dados de forma segura em um banco de dados relacional.

## Funcionalidades

- **Adicionar Receitas e Despesas:** Registre suas movimentações financeiras com descrição e valor.
- **Visualizar Extrato:** Consulte o histórico completo de transações com ID, tipo, descrição, valor e data.
- **Cálculo de Saldo:** Visualize seu saldo atualizado automaticamente com base nas entradas e saídas.
- **Remover Transações:** Exclua registros incorretos ou antigos através do ID da transação.

## Tecnologias e Arquitetura

- **Linguagem:** Python 3
- **Banco de Dados:** SQLite3 (Nativo)
- **Arquitetura:** Aplicação modularizada (Separation of Concerns), dividindo a interface do usuário, as regras de negócio e a conexão com o banco de dados.
- **Segurança:** Uso de *queries* parametrizadas para prevenção contra *SQL Injection*.

## Estrutura do Projeto

\`\`\`text
gerenciador_financas/
│
├── database.py       # Configuração e conexão com o SQLite
├── manager.py        # Regras de negócio e operações CRUD
├── main.py           # Interface interativa de linha de comando
└── financas.db       # Banco de dados gerado automaticamente
\`\`\`

## Como executar na sua máquina

1. Certifique-se de ter o [Python](https://www.python.org/) instalado.
2. Clone este repositório:
   \`\`\`bash
   git clone https://github.com/SEU_USUARIO/gerenciador_financas.git
   \`\`\`
3. Acesse a pasta do projeto:
   \`\`\`bash
   cd gerenciador_financas
   \`\`\`
4. Execute o arquivo principal:
   \`\`\`bash
   python main.py 
   # ou utilize 'py main.py' no Windows / 'python3 main.py' no Linux/Mac
   \`\`\`

---