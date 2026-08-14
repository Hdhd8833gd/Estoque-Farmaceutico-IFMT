from rich import print
from rich.panel import Panel
CYAN = "\033[36m"
RESET = "\033[0m"

estoque = {"AMOXILINA": 23, "DIPIRONA": 31, "DORFLEX": 12, "BUSCOPAN": 6,
           "PARACETAMOL": 50, "DORALGINA": 8, "EPOCLER": 17}

while True:

    print("_____Estoque______")

    decisao1 = int(input("[1] -- Abrir estoque \n[2] -- Fechar programa "))

    if decisao1 == 1:
        print(f"---Estoque---\n[cyan]{estoque}[/cyan]")

        search = int(input("[1] Buscar Medicamento\n[2] Adicionar Medicamento "))

        if search == 1:
            buscar = input("Digite o nome do produto: ").strip().upper()

            if buscar in estoque:
                print(f"{buscar} Quantidade: {estoque[buscar]}")
             
        elif search == 2:
            chav = input("Digite o produto: ").strip().upper()
            valor = int(input("Digite a quantidade: "))
            estoque[chav] = valor  #Aqui o python vai inserir o novo medicamento no dicíonario {estoque}
            print(f"Produto adicionado\n {estoque}")

        else:
            print("[red]Nenhum valor válido[/red]")

    else:
        print("[red]Programa Encerrado[/red]")
        break

    print(123)