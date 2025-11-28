from db import executar_consulta, executar_comando
from login import verificar_admin

# --- LISTAR CLIENTES ---
def listar_clientes():
    """Lista todos os clientes cadastrados."""
    sql = "SELECT ID_CLIENTE, NOME, TELEFONE, EMAIL FROM CLIENTE ORDER BY NOME"
    executar_consulta(sql, None)

# --- INSERIR CLIENTE ---
def inserir_cliente():
    """Insere um novo cliente (apenas para administradores)."""
    if not verificar_admin():
        return

    print("\n--- Inserir Novo Cliente ---")
    nome = input("Nome: ")
    telefone = input("Telefone: ")
    email = input("Email: ")

    sql = "INSERT INTO CLIENTE (NOME, TELEFONE, EMAIL) VALUES (%s, %s, %s)"
    if executar_comando(sql, (nome, telefone, email)):
        print(f"\nCliente '{nome}' inserido com sucesso.")

# --- ATUALIZAR CLIENTE ---
def atualizar_cliente():
    """Atualiza os dados de um cliente pelo ID (apenas administradores)."""
    if not verificar_admin():
        return

    listar_clientes()
    cliente_id = input("\nDigite o ID do cliente que deseja atualizar: ")

    print("\n--- Atualizar Cliente ---")
    print("Deixe em branco para não alterar o campo.")
    novo_nome = input("Novo Nome: ")
    novo_telefone = input("Novo Telefone: ")
    novo_email = input("Novo Email: ")

    campos_para_atualizar = []
    valores = []

    if novo_nome:
        campos_para_atualizar.append("NOME = %s")
        valores.append(novo_nome)
    if novo_telefone:
        campos_para_atualizar.append("TELEFONE = %s")
        valores.append(novo_telefone)
    if novo_email:
        campos_para_atualizar.append("EMAIL = %s")
        valores.append(novo_email)

    if not campos_para_atualizar:
        print("\nNenhum campo para atualizar foi fornecido.")
        return

    sql = "UPDATE CLIENTE SET " + ", ".join(campos_para_atualizar) + " WHERE ID_CLIENTE = %s"
    valores.append(cliente_id)

    if executar_comando(sql, tuple(valores)):
        print(f"\nCliente com ID {cliente_id} atualizado com sucesso.")
    else:
        print(f"\nFalha ao atualizar cliente com ID {cliente_id}.")

# --- DELETAR CLIENTE ---
def deletar_cliente():
    """Deleta um cliente pelo ID (apenas administradores)."""
    if not verificar_admin():
        return

    listar_clientes()
    cliente_id = input("\nDigite o ID do cliente que deseja deletar: ")
    sql = "DELETE FROM cliente WHERE id_cliente = %s"

    if executar_comando(sql, (cliente_id,)):
        print(f"\nCliente com ID {cliente_id} deletado com sucesso.")
