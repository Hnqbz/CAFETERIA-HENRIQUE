from db import executar_consulta, executar_comando
from login import verificar_admin


def listar_pagamentos():
    """Lista todos os pagamentos com detalhes do pedido e método."""
    sql = """
    SELECT 
        pag.id_pagamento, 
        pag.valor_pago, 
        pag.data_hora,
        p.numero_pedido, 
        mp.tipo AS metodo
    FROM pagamento pag
    JOIN pedido p ON p.id_pedido = pag.pedido_id
    JOIN metodo_de_pagamento mp ON mp.id_metodo = pag.metodo_id
    ORDER BY pag.data_hora DESC
    """
    
    executar_consulta(sql, None)


def inserir_pagamento():
    """Insere um novo pagamento (apenas admin)."""
    
    if not verificar_admin():
        return

    print("\n--- Inserir Novo Pagamento ---")

    valor = input("Valor Pago: ")
    pedido_id = input("ID do Pedido (FK): ")
    metodo_id = input("ID do Método de Pagamento (FK): ")

    sql = """
    INSERT INTO pagamento (valor_pago, pedido_id, metodo_id) 
    VALUES (%s, %s, %s)
    """

    if executar_comando(sql, (valor, pedido_id, metodo_id)):
        print("\nPagamento inserido com sucesso.")

def atualizar_pagamento():
    """Atualiza um pagamento pelo ID (apenas admin)."""
    if not verificar_admin():
        return

    listar_pagamentos()
    pagamento_id = input("\nDigite o ID do pagamento que deseja atualizar: ")

    print("\n--- Atualizar Pagamento ---")
    print("Deixe em branco para não alterar o campo.")
    novo_valor = input("Novo Valor Pago: ")
    novo_pedido_id = input("Novo ID do Pedido (FK): ")
    novo_metodo_id = input("Novo ID do Método de Pagamento (FK): ")

    campos_para_atualizar = []
    valores = []

    if novo_valor:
        campos_para_atualizar.append("valor_pago = %s")
        valores.append(novo_valor)
    if novo_pedido_id:
        campos_para_atualizar.append("pedido_id = %s")
        valores.append(novo_pedido_id)
    if novo_metodo_id:
        campos_para_atualizar.append("metodo_id = %s")
        valores.append(novo_metodo_id)

    if not campos_para_atualizar:
        print("\nNenhum campo para atualizar foi fornecido.")
        return

    sql = "UPDATE pagamento SET " + ", ".join(campos_para_atualizar) + " WHERE id_pagamento = %s"
    valores.append(pagamento_id)

    if executar_comando(sql, tuple(valores)):
        print(f"\nPagamento com ID {pagamento_id} atualizado com sucesso.")
    else:
        print(f"\nFalha ao atualizar pagamento com ID {pagamento_id}.")
def deletar_pagamento():
    """Deleta um pagamento pelo ID (apenas admin)."""
    if not verificar_admin():
        return

    listar_pagamentos()
    pagamento_id = input("\nDigite o ID do pagamento que deseja deletar: ")
    sql = "DELETE FROM pagamento WHERE id_pagamento = %s"

    if executar_comando(sql, (pagamento_id,)):
        print(f"\nPagamento com ID {pagamento_id} deletado com sucesso.")
