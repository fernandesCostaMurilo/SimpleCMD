import time
import os
import webbrowser

print(" " * 50 + "BEM VINDO AO Simple_CMD")
print("=" * 120 )


logo = r"""
            ^
           / \__                      ███████╗██╗███╗   ███╗██████╗ ██╗     ███████╗
          (    @\___                  ██╔════╝██║████╗ ████║██╔══██╗██║     ██╔════╝
          /         O                 ███████╗██║██╔████╔██║██████╔╝██║     █████╗
         /   (_____/                  ╚════██║██║██║╚██╔╝██║██╔═══╝ ██║     ██╔══╝
        /_____/   U                   ███████║██║██║ ╚═╝ ██║██║     ███████╗███████╗
                                      ╚══════╝╚═╝╚═╝     ╚═╝╚═╝     ╚══════╝╚══════╝

                                         ██████╗███╗   ███╗██████╗
                                        ██╔════╝████╗ ████║██╔══██╗
                                        ██║     ██╔████╔██║██║  ██║
                                        ██║     ██║╚██╔╝██║██║  ██║
                                        ╚██████╗██║ ╚═╝ ██║██████╔╝
                                         ╚═════╝╚═╝     ╚═╝╚═════╝
"""

print(logo)
print("═" * 120)
print("                                        Simple_CMD 2.0 - Ferramentas para Terminal")
print("═" * 120)

senha_correta = 12345
senha = int(input("Qual a senha?: "))

while senha != senha_correta:
    print("Senha incorreta, tente novamente.")
    senha = int(input("Qual a senha?: "))

print("Seja bem-vindo(a)!")
print("Você acabou de entrar no Simple_CMD 2.0")



# O MENU FICA EM UM LOOP
while True:

    print("\n===== MENU =====")
    print("1 - GERENCIADOR DE ARQUIVOS")
    print("2 - Papagaio")
    print("3 - Clima")
    print("4 - systeminfo")
    print("5 - Limpar a tela")
    print("6 - Efeito Matrix")
    print("7 - Ferramentas de Rede")

    print("10 - AJUDA")
    print("0 - Sair")

    desejo = int(input("\nO que você deseja?: "))

    
    if desejo == 1:
        while True:
            print("\n===== GERENCIADOR DE ARQUIVOS =====")
            print("Diretório atual:", os.getcwd())
            print("1  - Entrar em uma pasta")
            print("2  - Listar arquivos")
            print("3  - Criar arquivo")
            print("4  - Abrir arquivo")
            print("5  - Excluir arquivo")
            print("6  - Criar pasta")
            print("7  - where")
            print("8  - find")
            print("9  - findstr")
            print("10 - sort")
            print("11 - clip")
            print("12 - more")
            print("13 - assoc")
            print("14 - ftype")
            print("15 - subst")
            print("16 - Voltar ao menu principal")

            opcao = input("\nEscolha uma opção: ")

            if opcao == "1":
                destino = input("Digite o caminho da pasta: ")

                try:
                    os.chdir(destino)
                    print("\nDiretório alterado com sucesso!")
                    print("Diretório atual:", os.getcwd())
                except FileNotFoundError:
                    print("Pasta não encontrada.")

                input("\nPressione Enter para continuar...")

            elif opcao == "2":
                print("\nArquivos da pasta:\n")

                try:
                    for arquivo in os.listdir():
                        print(arquivo)
                except Exception as erro:
                    print("Erro:", erro)

                input("\nPressione Enter para continuar...")

            elif opcao == "3":
                nome = input("Nome do arquivo: ")

                try:
                    with open(nome, "w") as arquivo:
                        arquivo.write("")
                    print("Arquivo criado com sucesso!")
                except Exception as erro:
                    print("Erro:", erro)

                input("\nPressione Enter para continuar...")

            elif opcao == "4":
                nome = input("Nome do arquivo: ")

                try:
                    with open(nome, "r", encoding="utf-8") as arquivo:
                        print("\n===== CONTEÚDO =====\n")
                        print(arquivo.read())
                except FileNotFoundError:
                    print("Arquivo não encontrado.")

                input("\nPressione Enter para continuar...")

            elif opcao == "5":
                nome = input("Nome do arquivo: ")

                try:
                    os.remove(nome)
                    print("Arquivo excluído com sucesso!")
                except FileNotFoundError:
                    print("Arquivo não encontrado.")

                input("\nPressione Enter para continuar...")

            elif opcao == "6":
                nome = input("Nome da pasta: ")

                try:
                    os.mkdir(nome)
                    print("Pasta criada com sucesso!")
                except FileExistsError:
                    print("Essa pasta já existe.")

                input("\nPressione Enter para continuar...")

            elif opcao == "7":
                programa = input("Digite o nome do programa: ")
                os.system(f"where {programa}")
                input("\nPressione Enter para continuar...")

            elif opcao == "8":
                palavra = input("Palavra que deseja procurar: ")
                arquivo = input("Arquivo: ")
                os.system(f'find "{palavra}" "{arquivo}"')
                input("\nPressione Enter para continuar...")

            elif opcao == "9":
                palavra = input("Texto que deseja procurar: ")
                arquivo = input("Arquivo: ")
                os.system(f'findstr "{palavra}" "{arquivo}"')
                input("\nPressione Enter para continuar...")

            elif opcao == "10":
                arquivo = input("Arquivo para ordenar: ")
                os.system(f"sort < {arquivo}")
                input("\nPressione Enter para continuar...")

            elif opcao == "11":
                comando = input("Digite um comando para copiar a saída: ")
                os.system(f"{comando} | clip")
                print("Saída copiada para a área de transferência.")
                input("\nPressione Enter para continuar...")

            elif opcao == "12":
                arquivo = input("Arquivo: ")
                os.system(f"more {arquivo}")
                input("\nPressione Enter para continuar...")

            elif opcao == "13":
                extensao = input("Digite a extensão (Ex: .txt): ")
                os.system(f"assoc {extensao}")
                input("\nPressione Enter para continuar...")

            elif opcao == "14":
                tipo = input("Digite o tipo do arquivo (Ex: txtfile): ")
                os.system(f"ftype {tipo}")
                input("\nPressione Enter para continuar...")

            elif opcao == "15":
                letra = input("Letra da unidade (Ex: X): ")
                pasta = input("Caminho da pasta: ")
                os.system(f'subst {letra}: "{pasta}"')
                input("\nPressione Enter para continuar...")

            elif opcao == "16":
                break

            else:
                print("Opção inválida.")
                input("\nPressione Enter para continuar...")


    elif desejo == 2:
        print("Você selecionou a opção 'Papagaio'.")
        print(".")
        time.sleep(1)
        print(".")
        time.sleep(1)
        print(".")
        time.sleep(1)

        os.system("curl parrot.live")
        input("\nPressione Enter para voltar ao menu...")
    elif desejo == 3:
            print("Você selecionou a opção 'CLIMA'.")
            print(".")
            time.sleep(1)
            print(".")
            time.sleep(1)
            print(".")
            time.sleep(1)

            os.system(f"curl wttr.in")

            input("\nPressione Enter para voltar ao menu...")
    elif desejo == 4:
            print("Você selecionou a opção 'Systeminfo'.")
            print(".")
            time.sleep(1)
            print(".")
            time.sleep(1)
            print(".")
            time.sleep(1)

            os.system(f"systeminfo")

            input("\nPressione Enter para voltar ao menu...")

            input("\nPressione Enter para voltar ao menu...")
    elif desejo == 5:
            print("Você selecionou a opção 'Limpar a tela'.")
            print(".")
            time.sleep(1)
            print(".")
            time.sleep(1)
            print(".")
            time.sleep(1)

            os.system(f"cls")

            input("\nPressione Enter para voltar ao menu...")
    elif desejo == 6:
            print("Você selecionou a opção 'Efeito Matrix'.")
            print(".")
            time.sleep(1)
            print(".")
            time.sleep(1)
            print(".")
            time.sleep(1)

            os.system(f"color a ")
            os.system(f"tree ")

            input("\nPressione Enter para voltar ao menu...")
    elif desejo == 7:
        while True:
            print("\n========== FERRAMENTAS DE REDE ==========")
            print("1  - Ping")
            print("2  - ipconfig")
            print("3  - ipconfig /all")
            print("4  - ipconfig /flushdns")
            print("5  - ipconfig /release")
            print("6  - ipconfig /renew")
            print("7  - tracert")
            print("8  - pathping")
            print("9  - netstat")
            print("10 - arp")
            print("11 - nslookup")
            print("12 - hostname")
            print("13 - route")
            print("14 - getmac")
            print("15 - nbtstat")
            print("16 - telnet")
            print("17 - ftp")
            print("18 - curl")
            print("19 - ssh")
            print("0  - Voltar")

            op = input("\nEscolha uma opção: ")

            if op == "1":
                destino = input("Digite o IP ou domínio: ")
                os.system(f"ping {destino}")

            elif op == "2":
                os.system("ipconfig")

            elif op == "3":
                os.system("ipconfig /all")

            elif op == "4":
                os.system("ipconfig /flushdns")

            elif op == "5":
                os.system("ipconfig /release")

            elif op == "6":
                os.system("ipconfig /renew")

            elif op == "7":
                destino = input("Digite o IP ou domínio: ")
                os.system(f"tracert {destino}")

            elif op == "8":
                destino = input("Digite o IP ou domínio: ")
                os.system(f"pathping {destino}")

            elif op == "9":
                os.system("netstat")

            elif op == "10":
                os.system("arp -a")

            elif op == "11":
                dominio = input("Digite o domínio: ")
                os.system(f"nslookup {dominio}")

            elif op == "12":
                os.system("hostname")

            elif op == "13":
                os.system("route print")

            elif op == "14":
                os.system("getmac")

            elif op == "15":
                os.system("nbtstat -n")

            elif op == "16":
                host = input("Host: ")
                porta = input("Porta: ")
                os.system(f"telnet {host} {porta}")

            elif op == "17":
                servidor = input("Servidor FTP: ")
                os.system(f"ftp {servidor}")

            elif op == "18":
                url = input("Digite a URL: ")
                os.system(f"curl {url}")

            elif op == "19":
                usuario = input("Usuário: ")
                host = input("Host: ")
                os.system(f"ssh {usuario}@{host}")

            elif op == "0":
                break

            else:
                print("Opção inválida.")

            input("\nPressione Enter para continuar...")

    elif desejo == 10:
        pasta = os.path.dirname(os.path.abspath(__file__))
        manual = os.path.join(pasta, "Instruções.html")

        if os.path.exists(manual):
            webbrowser.open(f"file://{manual}")
        else:
            print("❌ Não foi possível encontrar o arquivo:")
            print(manual)

        input("\nPressione Enter para continuar...")