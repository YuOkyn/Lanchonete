import math
import sqlite3
cx = sqlite3.connect("lanchonete.db")
cs = cx.cursor()
cs.execute("""
create table if not exists clientes (CPF text primary key not null, nome varchar(15) not null, email varchar(30), tel text, pontos integer default 0);
""")
while True:
    fidel = input("Bem vindo à nossa lanchonete, deseja fidelidade? s/n ").lower()
    if fidel == "s" or fidel == "n":
        break
    print("Opção inválida!")
if fidel == "s":
    CPF = input("Digite o seu cpf (apenas números)")
    cs.execute("""
select * from clientes where CPF = ?
""", (CPF,))
    cliente = cs.fetchone()
    if cliente:
        print(f"Olá {cliente[1]}, você possui {cliente[4]} pontos de fidelidade")
        nome = cliente[1]
    else:
        print("Parece que você é novo por aqui, vamos fazer o seu cadastro")
        nome = input("Digite o seu nome")
        email = input("Digite o seu email")
        tel = input("Digite o seu tel")
        cs.execute("""
insert into clientes (CPF,nome,email,tel) values (?,?,?,?)
""", (CPF,nome,email,tel))
        cx.commit()
        print(f"{nome}, seu cadastro foi concluído, o que vai querer hoje?")
elif fidel == "n":
    nome = input("Como deseja ser chamado? ")
    print(f"{nome}, o que vai querer hoje?")
carrinho = []
disp = {}
qtd_carrinho = {}
valor_carrinho = 0
while True:
    
    cs.execute("""
    select * from lanches;
    """)
    lanches = cs.fetchall()
    for lanche in lanches:
        disp[lanche[0]] = lanche[3]-qtd_carrinho.get(lanche[0], 0)
        print(f"({lanche[0]}) {lanche[1]} R${lanche[2]} Qtd:{disp[lanche[0]]}")
    while True:
        existe = False
        opcao = int(input(""))
        cs.execute("""
    select * from lanches where id = ?
    """, (opcao,))
        lanche = cs.fetchone()
        if not lanche:
            print("Opção inválida")
        else:
            break
    while True:
        qtd = int(input(f"Quantas unidades de {lanche[1]} deseja? "))
        if qtd <= disp[opcao] and qtd > 0:
            break
        print("Quantidade indisponível!")
    for item in carrinho:
        if item[0] == opcao:
            existe = True
    if not existe:
        carrinho.append([lanche[0],lanche[1], lanche[2], qtd, qtd*lanche[2]])
        qtd_carrinho[lanche[0]] = qtd
    else:
        i = 0
        for item in carrinho:
            if item[0] == opcao:
                carrinho[i][3] += qtd
                carrinho[i][4] += qtd*carrinho[i][2]
                qtd_carrinho[lanche[0]] += qtd
            else:
                i += 1
    print("O seu carrinho atual é:")
    for item in carrinho:
        print(f"{item[1]} R${item[2]} Qtd: {item[3]} Total: {item[3]*item[2]}")
    while True:
        add = input("Deseja adicionar mais alguma coisa? s/n ").lower()
        if add == "s" or add == "n":
            break
        print("Opção inválida!")
    if add == "n":
        break
for compra in carrinho:
    valor_carrinho += compra[4]
    cs.execute("""
select qtd from lanches where id = ?;
""", (compra[0],))
    qtd = cs.fetchone()
    cs.execute("""
update lanches set qtd = ? where id = ?;
""", (qtd[0]-compra[3], compra[0]))
if fidel == "s":
    cs.execute("""
 select pontos from clientes where CPF = ?;
""", (CPF,))
    pontos = cs.fetchone()
    cs.execute("""
update clientes set pontos = ? where CPF = ?;
""", (int(pontos[0]) + math.ceil(valor_carrinho), CPF))
    print(f"Compra de R${valor_carrinho} realizada com sucesso! você acumulou {math.ceil(valor_carrinho)} de pontos")
else:
    print(f"Compra no valor de {valor_carrinho} concluida com sucesso!")
cx.commit()