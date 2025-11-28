import sys
from db import executar_consulta, executar_comando
from login import login_administrador, status_login
import clientes
import cardapio
import pedidos
import pagamentos
from clientes import deletar_cliente, atualizar_cliente
from cardapio import deletar_item_cardapio, atualizar_item_cardapio
from pedidos import deletar_pedido, atualizar_pedido
from pagamentos import deletar_pagamento, atualizar_pagamento



def executar_sql_admin():
    """Permite ao administrador executar comandos SQL (SELECT, INSERT, DELETE)."""
    if not status_login():
        print("\n--- ACESSO NEGADO: Esta função requer login de administrador. ---\n")
        return

    print("\n--- Executar Comando SQL (SELECT, INSERT, DELETE) ---")
    print("Use com cautela. Ex: INSERT INTO metodo_de_pagamento (tipo) VALUES ('VALE');")
    sql = input("Digite seu comando SQL: ").strip()
    
    sql_upper = sql.upper()

    # SELECT
    if sql_upper.startswith("SELECT"):
        executar_consulta(sql, "Comando SQL")

    # INSERT / DELETE
    elif sql_upper.startswith(("INSERT", "DELETE")):
        if executar_comando(sql):
            print("\nComando SQL executado com sucesso.")
        else:
            print("\nFalha ao executar comando SQL.")

    else:
        print("\n--- Comando SQL não reconhecido ou não permitido. ---")


def menu_completo():

    while True:
        status = "ADMINISTRADOR LOGADO" if status_login() else "VISITANTE"
        print("\n" + "=" * 50)
        print(f" MINI-SISTEMA CAFETERIA B&Q ({status}) - MENU COMPLETO")
        print("=" * 50)
        print("1. Listar Clientes")
        print("2. Listar Cardápio")
        print("3. Listar Pedidos (com Clientes)")
        print("4. Listar Pagamentos (com Pedido e Método)")
        print("5. Inserir Novo Cliente (Admin)")
        print("6. Inserir Item no Cardápio (Admin)")
        print("7. Inserir Novo Pedido (Admin)")
        print("8. Inserir Novo Pagamento (Admin)")
        print("A1. Atualizar Cliente (Admin)")
        print("A2. Atualizar Item do Cardápio (Admin)")
        print("A3. Atualizar Pedido (Admin)")
        print("A4. Atualizar Pagamento (Admin)")
        print("D1. Deletar Cliente")
        print("D2. Deletar Item do Cardápio")
        print("D3. Deletar Pedido")
        print("D4. Deletar Pagamento")
        print("L. Login de Administrador")
        print("S. Sair")
        print("=" * 50)

        escolha = input("Escolha uma opção: ").upper()

        if escolha == '1':
            clientes.listar_clientes()
        elif escolha == '2':
            cardapio.listar_cardapio()
        elif escolha == '3':
            pedidos.listar_pedidos()
        elif escolha == '4':
            pagamentos.listar_pagamentos()
        elif escolha == '5':
            clientes.inserir_cliente()
        elif escolha == '6':
            cardapio.inserir_item_cardapio()
        elif escolha == '7':
            pedidos.inserir_pedido_simples()
        elif escolha == '8':
            pagamentos.inserir_pagamento()
        elif escolha == 'A1':
            atualizar_cliente()
        elif escolha == 'A2':
            atualizar_item_cardapio()
        elif escolha == 'A3':
            atualizar_pedido()
        elif escolha == 'A4':
            atualizar_pagamento()
        elif escolha == 'D1':
            deletar_cliente()
        elif escolha == 'D2':
            deletar_item_cardapio()
        elif escolha == 'D3':
            deletar_pedido()
        elif escolha == 'D4':
            deletar_pagamento()
        elif escolha == 'L':
            login_administrador()
        elif escolha == 'S':
            print("\nSaindo do sistema. Até logo!")
            sys.exit(0)
        else:
            print("\nOpção inválida. Tente novamente.")


def menu_restrito():
    """Exibe o menu restrito para usuários não logados."""
    while True:
        status = "ADMINISTRADOR LOGADO" if status_login() else "VISITANTE"
        print("\n" + "=" * 50)
        print(f" MINI-SISTEMA CAFETERIA B&Q ({status}) - MENU RESTRITO")
        print("=" * 50)
        print("1. Listar Clientes")
        print("2. Listar Cardápio")
        print("3. Listar Pedidos (com Clientes)")
        print("4. Listar Pagamentos (com Pedido e Método)")
        print("5. Login de Administrador")
        print("6. Sair")
        print("=" * 50)

        escolha = input("Escolha uma opção: ").upper()

        if escolha == '1':
            clientes.listar_clientes()
        elif escolha == '2':
            cardapio.listar_cardapio()
        elif escolha == '3':
            pedidos.listar_pedidos()
        elif escolha == '4':
            pagamentos.listar_pagamentos()
        elif escolha in ('5', 'L'):
            login_administrador()
            return  # Volta ao menu principal após login
        elif escolha in ('6', 'S'):
            print("\nSaindo do sistema. Até logo!")
            sys.exit(0)
        else:
            print("\nOpção inválida. Tente novamente.")


def menu_principal():
    """Define qual menu exibir com base no status de login."""
    while True:
        if status_login():
            menu_completo()
        else:
            menu_restrito()


if __name__ == '__main__':
    menu_principal()