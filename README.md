# Lanchonete
 Sistema de Gestão de Lanchonete

Projeto desenvolvido em Python com banco de dados SQLite, simulando o funcionamento básico de uma lanchonete.

A aplicação permite gerenciar produtos e estoque, cadastrar clientes e realizar compras por meio de um carrinho com sistema de fidelidade.

 Funcionalidades

Gestão de estoque

- Cadastro de lanches.
- Consulta dos produtos cadastrados.
- Reposição de estoque.
- Exclusão de produtos.

Sistema de vendas

- Consulta de produtos disponíveis.
- Adição de produtos ao carrinho.
- Atualização automática de quantidades e subtotais.
- Cálculo do valor total da compra.
- Desconto das unidades vendidas no estoque.

Cadastro e fidelidade

- Cadastro de clientes por CPF.
- Consulta de clientes cadastrados.
- Acúmulo de pontos de fidelidade conforme o valor da compra, com arredondamento para cima.

 Tecnologias utilizadas

- Python — lógica e desenvolvimento da aplicação.
- SQLite — armazenamento e gerenciamento dos dados.
- SQL — operações de cadastro, consulta, atualização e exclusão (CRUD).

 Organização

- "lanchonete.py" — execução das vendas, carrinho e fidelidade.
- "Gestão de estoque.py" — gerenciamento dos produtos e quantidades.
- "lanchonete.db" — banco de dados SQLite, criado durante a execução.

 Como executar

1. Instale o Python 3.
2. Clone este repositório:
   git clone URL_DO_REPOSITORIO
3. Entre na pasta do projeto.
4. Execute primeiro o gerenciamento de estoque:
   python "Gestão de estoque.py"
5. Execute o sistema de vendas:
   python lanchonete.py

 Objetivo

Projeto desenvolvido com o objetivo de praticar lógica de programação, manipulação de estruturas de dados, integração com banco de dados e operações CRUD utilizando Python e SQLite.