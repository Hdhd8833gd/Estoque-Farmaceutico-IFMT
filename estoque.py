from rich import print
from rich.panel import Panel

estoque = {"AMOXILINA": 23, "DIPIRONA": 31, "DORFLEX": 12, "BUSCOPAN": 6,
           "PARACETAMOL": 50, "DORALGINA": 8, "EPOCLER": 17, "ASPIRINA": 20,
           "NOVALGINA": 9, "BENEGRIP": 25,"RIVOTRIL": 41,"FLUCONAZOL": 3,
             "CATAFLAM": 4, "NEOSALDINA": 34, "TYLENOL": 6, "ALIVIUM": 23,
               "DECONGEX": 37}

senha_historico = "1234" #senha correta que será verificada na linha 49
historico = []

#o programa armezena variaveis fora do while
#toda vez que o codigo ser rodado,
#as variaveis serão mantidas 
#pois elas estão fora do while
while True:

    print(Panel(f"", title="[white]Estoque Atual[/white]", subtitle="[white]Farmácia[/white]", border_style="cyan"))

    usuario = str(input("Digite seu nome: "))
    historico.append(usuario)

    decisao1 = str(input("[1] -- Abrir estoque \n[2] -- Fechar programa \n[3] -- Abrir histórico \n[4] -- Configurações ")).strip()

    if decisao1 == "1":
        print(Panel(f"{estoque}", title="[white]Estoque[/white]", border_style="cyan"))

        search = str(input("[0] Voltar\n[1] Buscar Medicamento\n[2] Adicionar Medicamento ")).strip()

        if search == "0":
            continue

        elif search == "1":
            print(Panel(f"", title="[white]Procurar produto[/white]", border_style="cyan"))
            buscar = input("Digite o nome do produto: ").strip().upper()

            if buscar in estoque:
                print(f"[green]{buscar}[/green] Quantidade em estoque: {estoque[buscar]}")
             
        elif search == "2":
            chav = input("Digite o produto: ").strip().upper()
            valor = int(input("Digite a quantidade: "))
            estoque[chav] = valor  #Aqui o python vai inserir o novo medicamento no dicíonario {estoque}
            print(Panel(f"Produto adicionado\n {estoque}", border_style="cyan"))

        else:
            print("[red]Nenhum valor válido[/red]")
            continue

    elif decisao1 == "2":
        break

    elif decisao1 == "3":
        password = (input("Insira o PIN: "))

        if password == senha_historico:
            mensagem = f"[green]PIN correto[/green] \nUsuarios recentes \n{historico}" #o usuario mais recente irá entrar no indexador 0
            print(mensagem)

        else:
            print("[red]PIN inválido[/red]")
            continue
    
    elif decisao1 == "4":
       decisao_senha = input("----\n[1] -- Trocar senha ").strip()

       if decisao_senha == "1":
          senha_atual = input("Digite o PIN atual: ")

          if senha_atual == senha_historico:
              novo_PIN = input("Digite o novo PIN: ")
              senha_historico = novo_PIN
              print("[green]PIN alterado[/green]")
              continue
          else:
             print("[red]Erro[/red]")  

       else:
           print("[red]Erro[/red]")  
           continue


    else:
        continue