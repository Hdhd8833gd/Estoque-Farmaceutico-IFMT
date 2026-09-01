from rich import print
from rich.panel import Panel

estoque = {"AMOXILINA": 23, "DIPIRONA": 31, "DORFLEX": 12, "BUSCOPAN": 6,
           "PARACETAMOL": 50, "DORALGINA": 8, "EPOCLER": 17, "ASPIRINA": 20,
           "NOVALGINA": 9, "BENEGRIP": 25,"RIVOTRIL": 41,"FLUCONAZOL": 3,
             "CATAFLAM": 4, "NEOSALDINA": 34, "TYLENOL": 6, "ALIVIUM": 23,
               "DECONGEX": 37}

senha_historico = "1234"
historico = []

while True:

    print(Panel(f"", title="[white]Estoque Atual[/white]", subtitle="[white]Farmácia[/white]", border_style="cyan"))

    usuario = str(input("Digite seu nome: "))
    historico.append(usuario)

    decisao1 = int(input("[1] -- Abrir estoque \n[2] -- Fechar programa \n[3] -- Abrir histórico"))

    if decisao1 == 1:
        print(Panel(f"{estoque}", title="[white]Estoque[/white]", border_style="cyan"))

        search = int(input("[0] Voltar\n[1] Buscar Medicamento\n[2] Adicionar Medicamento "))

        if search == 0:
            continue

        elif search == 1:
            print(Panel(f"", title="[white]Procurar produto[/white]", border_style="cyan"))
            buscar = input("Digite o nome do produto: ").strip().upper()

            if buscar in estoque:
                print(f"[green]{buscar}[/green] Quantidade em estoque: {estoque[buscar]}")
             
        elif search == 2:
            chav = input("Digite o produto: ").strip().upper()
            valor = int(input("Digite a quantidade: "))
            estoque[chav] = valor  #Aqui o python vai inserir o novo medicamento no dicíonario {estoque}
            print(Panel(f"Produto adicionado\n {estoque}", border_style="cyan"))

        else:
            print("[red]Nenhum valor válido[/red]")
            continue
    elif decisao1 == 3:
        password = (input("Insira o PIN: "))

        if password == senha_historico:
            mensagem = f"[green]PIN correto[/green] \nUsuarios recentes \n{historico}"
            print(mensagem)

        else:
            print("[red]PIN inválido[/red]")
            continue

    else:
        print("[red]Programa Encerrado[/red]")
        break