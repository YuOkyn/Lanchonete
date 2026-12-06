import sqlite3
cx = sqlite3.connect("lanchonete.db")
cs = cx.cursor()
cs.execute("""
create table if not exists lanches (id integer primary key autoincrement, lanche varchar(10) not null, valor decimal(4,2), qtd integer);
""")
while True:
    while True:
        acao = input("Digite 'inserir' para inserir um lanche, 'show' para mostrar a lista ou 'delete' para descartar: ").lower()
        if acao == "inserir" or acao == "show" or acao == "delete":
            break
        print("Opção inválida!")
    if acao == "inserir":
        qtd_lanches = int(input("Quantos tipos de lanches deseja adicionar? "))
        for i in range (0,qtd_lanches):
            nome = input("Nome do lanche: ")
            qtd = int(input(f"Quantidade de {nome} desejada: "))
            cs.execute("""
    select * from lanches where lanche = ?;
    """, (nome,))
            lanche = cs.fetchone()
            if lanche:
                print("Esse lanche já existe, a quantidade será atualizada")
                cs.execute("""
    update lanches set qtd = ? where lanche = ?;
    """, ((lanche[3]+qtd, nome)))
            else:
                valor = input("Valor do lanche: ")
                cs.execute("""
    insert into lanches (lanche, valor, qtd) values (?,?,?);
    """, (nome, valor, qtd))
            cx.commit()
    elif acao == "show":
        cs.execute("""
select * from lanches;
""")
        lanches = cs.fetchall()
        print("Estoque atual: ")
        for lanche in lanches:
            print(f"{lanche[0]} {lanche[1]} R${lanche[2]} Qtd:{lanche[3]}")
    elif acao == "delete":
        id = int(input("id do lanche: "))
        cs.execute("""
delete from lanches where id = ?;
""", (id,))
        cx.commit()