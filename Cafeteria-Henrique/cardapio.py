from db import executar_consulta, executar_comando
from login import verificar_admin


def listar_cardapio():
    """Lista os itens do cardápio."""

    sql = "SELECT id_cardapio, nome_item, preco FROM cardapio ORDER BY nome_item"
    executar_consulta(sql, "cardapio")


def inserir_item_cardapio():
    """Insere novo item no cardápio — requer login admin."""
    
    if not verificar_admin():
        return

    print("\n--- Inserir Novo Item no Cardápio ---")
    nome = input("Nome do Item: ")
    preco = input("Preço: ")

    sql = "INSERT INTO cardapio (nome_item, preco) VALUES (%s, %s)"
    
    if executar_comando(sql, (nome, preco)):
        print(f"\nItem '{nome}' inserido com sucesso!")

def atualizar_item_cardapio():
    """Atualiza um item do cardápio pelo ID (apenas admin)."""
    if not verificar_admin():
        return

    listar_cardapio()
    item_id = input("\nDigite o ID do item do cardápio que deseja atualizar: ")

    print("\n--- Atualizar Item do Cardápio ---")
    print("Deixe em branco para não alterar o campo.")
    novo_nome = input("Novo Nome do Item: ")
    novo_preco = input("Novo Preço: ")

    campos_para_atualizar = []
    valores = []

    if novo_nome:
        campos_para_atualizar.append("nome_item = %s")
        valores.append(novo_nome)
    if novo_preco:
        campos_para_atualizar.append("preco = %s")
        valores.append(novo_preco)

    if not campos_para_atualizar:
        print("\nNenhum campo para atualizar foi fornecido.")
        return

    sql = "UPDATE cardapio SET " + ", ".join(campos_para_atualizar) + " WHERE id_cardapio = %s"
    valores.append(item_id)

    if executar_comando(sql, tuple(valores)):
        print(f"\nItem do cardápio com ID {item_id} atualizado com sucesso.")
    else:
        print(f"\nFalha ao atualizar item do cardápio com ID {item_id}.")

def deletar_item_cardapio():
    """Deleta um item do cardápio pelo ID (apenas admin)."""
    if not verificar_admin():
        return

    listar_cardapio()
    item_id = input("\nDigite o ID do item do cardápio que deseja deletar: ")
    sql = "DELETE FROM cardapio WHERE id_cardapio = %s"

    if executar_comando(sql, (item_id,)):
        print(f"\nItem do cardápio com ID {item_id} deletado com sucesso.")

