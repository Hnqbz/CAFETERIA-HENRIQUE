from db import executar_consulta, executar_comando
from login import verificar_admin


def listar_pedidos():
    """Lista todos os pedidos cadastrados com detalhes do cliente."""
    sql = """
    SELECT 
        p.id_pedido,
        p.numero_pedido,
        c.nome AS cliente,
        p.data_hora,
        p.total
    FROM pedido p
    JOIN cliente c ON p.cliente_id = c.id_cliente
    ORDER BY p.data_hora DESC
    """
    executar_consulta(sql, None)


def inserir_pedido_simples():
    """Insere um novo pedido simplificado (apenas administradores)."""

    # Verifica se o administrador está logado
    if not verificar_admin():
        return

    print("\n--- Inserir Novo Pedido (Simplificado) ---")
    numero_pedido = input("Número do Pedido: ")
    fk_cliente = input("ID do Cliente (FK): ")

    sql = "INSERT INTO pedido (numero_pedido, total, cliente_id) VALUES (%s, 0.00, %s)"
    executar_comando(sql, (numero_pedido, fk_cliente))
    print("\nPedido inserido.")

def atualizar_pedido():
    """Atualiza um pedido pelo ID (apenas admin)."""
    if not verificar_admin():
        return

    listar_pedidos()
    pedido_id = input("\nDigite o ID do pedido que deseja atualizar: ")

    print("\n--- Atualizar Pedido ---")
    print("Deixe em branco para não alterar o campo.")
    novo_numero = input("Novo Número do Pedido: ")
    novo_cliente_id = input("Novo ID do Cliente (FK): ")
    novo_total = input("Novo Total (se aplicável): ")

    campos_para_atualizar = []
    valores = []

    if novo_numero:
        campos_para_atualizar.append("numero_pedido = %s")
        valores.append(novo_numero)
    if novo_cliente_id:
        campos_para_atualizar.append("cliente_id = %s")
        valores.append(novo_cliente_id)
    if novo_total:
        campos_para_atualizar.append("total = %s")
        valores.append(novo_total)

    if not campos_para_atualizar:
        print("\nNenhum campo para atualizar foi fornecido.")
        return

    sql = "UPDATE pedido SET " + ", ".join(campos_para_atualizar) + " WHERE id_pedido = %s"
    valores.append(pedido_id)

    if executar_comando(sql, tuple(valores)):
        print(f"\nPedido com ID {pedido_id} atualizado com sucesso.")
    else:
        print(f"\nFalha ao atualizar pedido com ID {pedido_id}.")
def deletar_pedido():
    """Deleta um pedido pelo ID (apenas admin)."""
    if not verificar_admin():
        return

    listar_pedidos()
    pedido_id = input("\nDigite o ID do pedido que deseja deletar: ")
    sql = "DELETE FROM pedido WHERE id_pedido = %s"

    if executar_comando(sql, (pedido_id,)):
        print(f"\nPedido com ID {pedido_id} deletado com sucesso.")