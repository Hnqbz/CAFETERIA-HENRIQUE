import psycopg2
from tabulate import tabulate

# --- Configurações de Conexão ---
DB_HOST = "localhost"
DB_NAME = "postgres"
DB_USER = "postgres"
DB_PASS = "PAIN2015"
DB_PORT = "5432"


# --- Funções de Conexão e Execução ---

def executar_consulta(query, tabela_nome):
    """Executa uma consulta SELECT e imprime os resultados."""
    conn = None
    try:
        conn = psycopg2.connect(
            host=DB_HOST, database=DB_NAME, user=DB_USER,
            password=DB_PASS, port=DB_PORT, client_encoding='utf8'
        )
        cur = conn.cursor()

        # Linha corrigida para evitar o erro 'tuple' object has no attribute 'upper'
        nome_tabela_formatado = tabela_nome.upper() if tabela_nome else "NÃO ESPECIFICADA"
        print(f"\n--- Listando {nome_tabela_formatado} ---")

        cur.execute(query)

        registros = cur.fetchall()
        colunas = [desc[0] for desc in cur.description]

        if not registros:
            print(f"A tabela '{tabela_nome}' está vazia.")
            return

        print(tabulate(registros, headers=colunas, tablefmt="fancy_grid"))

        cur.close()

    except (Exception, psycopg2.Error) as error:
        print(f"\n[ERRO] Falha ao conectar ou executar consulta na tabela {tabela_nome}:")
        print(f"Detalhes: {error}")
        print("Verifique servidor PostgreSQL e credenciais.")
    finally:
        if conn is not None:
            conn.close()


def executar_select_e_retornar(query, parametros=None):
    """Executa uma consulta SELECT e retorna os resultados."""
    conn = None
    try:
        conn = psycopg2.connect(
            host=DB_HOST, database=DB_NAME, user=DB_USER,
            password=DB_PASS, port=DB_PORT, client_encoding='utf8'
        )
        cur = conn.cursor()

        cur.execute(query, parametros)
        resultados = cur.fetchall()
        cur.close()
        return resultados

    except (Exception, psycopg2.Error) as error:
        # Não imprime erro para evitar poluir a saída em caso de login falho
        return None
    finally:
        if conn is not None:
            conn.close()


def executar_comando(sql, parametros=None):
    """Executa comandos DELETE, etc."""
    conn = None
    try:
        conn = psycopg2.connect(
            host=DB_HOST, database=DB_NAME, user=DB_USER,
            password=DB_PASS, port=DB_PORT, client_encoding='utf8'
        )
        cur = conn.cursor()

        cur.execute(sql, parametros)
        conn.commit()

        print("\n[SUCESSO] Comando executado com sucesso.")
        cur.close()

    except (Exception, psycopg2.Error) as error:
        print("\n[ERRO] Falha ao executar comando:")
        print(f"Detalhes: {error}")
        if conn:
            conn.rollback()
    finally:
        if conn is not None:
            conn.close()


def executar_insercao(query, dados, tabela_nome):
    """Executa INSERT genérico."""
    conn = None
    try:
        conn = psycopg2.connect(
            host=DB_HOST, database=DB_NAME, user=DB_USER,
            password=DB_PASS, port=DB_PORT, client_encoding='utf8'
        )
        cur = conn.cursor()

        cur.execute(query, dados)
        conn.commit()

        print(f"\n[SUCESSO] Registro inserido na tabela '{tabela_nome}'.")
        cur.close()

    except (Exception, psycopg2.Error) as error:
        print(f"\n[ERRO] Falha ao inserir dados na tabela {tabela_nome}:")
        print(f"Detalhes: {error}")
    finally:
        if conn is not None:
            conn.close()


# --- SELECTS ---

def listar_cliente():
    executar_consulta("SELECT * FROM cliente LIMIT 10;", "cliente")

def listar_cardapio():
    executar_consulta("SELECT * FROM cardapio LIMIT 10;", "cardapio")

def listar_pedido():
    executar_consulta("SELECT * FROM pedido LIMIT 10;", "pedido")

def listar_item_pedido():
    executar_consulta("SELECT * FROM item_pedido LIMIT 10;", "item_pedido")

def listar_pagamento():
    executar_consulta("SELECT * FROM pagamento LIMIT 10;", "pagamento")

def listar_metodo_de_pagamento():
    executar_consulta("SELECT * FROM metodo_de_pagamento LIMIT 10;", "metodo_de_pagamento")


# --- INSERTS ---

def inserir_cliente():
    print("\n--- Inserir Novo Cliente ---")
    nome = input("Nome: ")
    telefone = input("Telefone: ")

    query = "INSERT INTO cliente (nome, telefone) VALUES (%s, %s);"
    dados = (nome, telefone)

    executar_insercao(query, dados, "cliente")


def inserir_metodo_de_pagamento():
    print("\n--- Inserir Método de Pagamento ---")
    nome = input("Nome do Método: ")

    query = "INSERT INTO metodo_de_pagamento (nome) VALUES (%s);"
    dados = (nome,)

    executar_insercao(query, dados, "metodo_de_pagamento")


def inserir_cardapio():
    print("\n--- Inserir Item do Cardápio ---")
    nome = input("Nome: ")
    descricao = input("Descrição: ")
    preco = input("Preço: ")

    try:
        preco_float = float(preco)
    except ValueError:
        print("[ERRO] Preço inválido.")
        return

    query = "INSERT INTO cardapio (nome, descricao, preco) VALUES (%s, %s, %s);"
    dados = (nome, descricao, preco_float)

    executar_insercao(query, dados, "cardapio")


def inserir_pedido():
    print("\n--- Inserir Pedido ---")
    cliente_id = input("ID do Cliente (FK): ")
    data_hora = input("Data e Hora (AAAA-MM-DD HH:MM:SS): ")

    query = "INSERT INTO pedido (cliente_id, data_hora) VALUES (%s, %s);"
    dados = (cliente_id, data_hora)

    executar_insercao(query, dados, "pedido")


def inserir_item_pedido():
    print("\n--- Inserir Item no Pedido ---")
    pedido_id = input("ID do Pedido: ")
    cardapio_id = input("ID do Item Cardápio: ")
    quantidade = input("Quantidade: ")

    try:
        quantidade_int = int(quantidade)
    except ValueError:
        print("[ERRO] Quantidade inválida.")
        return

    query = "INSERT INTO item_pedido (pedido_id, cardapio_id, quantidade) VALUES (%s, %s, %s);"
    dados = (pedido_id, cardapio_id, quantidade_int)

    executar_insercao(query, dados, "item_pedido")


def inserir_pagamento():
    print("\n--- Inserir Pagamento ---")
    pedido_id = input("ID do Pedido: ")
    metodo_pagamento_id = input("ID do Método de Pagamento: ")
    valor = input("Valor Total: ")

    try:
        valor_float = float(valor)
    except ValueError:
        print("[ERRO] Valor inválido.")
        return

    query = "INSERT INTO pagamento (pedido_id, metodo_pagamento_id, valor) VALUES (%s, %s, %s);"
    dados = (pedido_id, metodo_pagamento_id, valor_float)

    executar_insercao(query, dados, "pagamento")


# --- Menu Principal ---

def menu_principal():
    opcoes = {
        "1": ("Listar Cliente", listar_cliente),
        "2": ("Listar Cardápio", listar_cardapio),
        "3": ("Listar Pedido", listar_pedido),
        "4": ("Listar Item Pedido", listar_item_pedido),
        "5": ("Listar Pagamento", listar_pagamento),
        "6": ("Listar Método de Pagamento", listar_metodo_de_pagamento),

        "7": ("Inserir Cliente", inserir_cliente),
        "8": ("Inserir Método de Pagamento", inserir_metodo_de_pagamento),
        "9": ("Inserir Cardápio", inserir_cardapio),
        "10": ("Inserir Pedido", inserir_pedido),
        "11": ("Inserir Item Pedido", inserir_item_pedido),
        "12": ("Inserir Pagamento", inserir_pagamento),

        "0": ("Sair", None)
    }

    while True:
        print("\n" + "="*60)
        print(" MINI-SISTEMA DE GERENCIAMENTO PostgreSQL ")
        print("="*60)

        print("\n--- LISTAGENS ---")
        print("[1] Cliente | [2] Cardápio | [3] Pedido | [4] Item Pedido | [5] Pagamento | [6] Método Pagamento")

        print("\n--- INSERÇÕES ---")
        print("[7] Cliente | [8] Método Pagamento | [9] Cardápio | [10] Pedido | [11] Item Pedido | [12] Pagamento")

        print("\n[0] Sair")

        escolha = input("\nEscolha: ").strip()

        if escolha == "0":
            print("\nSaindo...")
            break

        if escolha in opcoes:
            funcao = opcoes[escolha][1]
            funcao()
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    menu_principal()
