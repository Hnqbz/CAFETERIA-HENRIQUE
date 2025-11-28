import bcrypt
import getpass
from db import executar_select_e_retornar

ADMIN_LOGADO = False


def login_administrador():
    global ADMIN_LOGADO

    usuario = input("Usuário: ").strip()
    senha_digitada = getpass.getpass("Senha: ")

    sql = "SELECT senha_hash FROM administradores WHERE usuario = %s"

    resultados = executar_select_e_retornar(sql, (usuario,))

    if resultados:
        senha_hash_db = resultados[0][0].encode("utf-8")

        if bcrypt.checkpw(senha_digitada.encode("utf-8"), senha_hash_db):
            ADMIN_LOGADO = True
            print("\n--- Login de Administrador BEM-SUCEDIDO! ---\n")
        else:
            print("\n--- Erro: Senha incorreta. ---\n")
    else:
        print("\n--- Erro: Usuário não encontrado. ---\n")


def status_login():
    """Retorna True se o administrador estiver logado."""
    return ADMIN_LOGADO


# ✅ AGORA verificar_admin É FUNÇÃO NORMAL (NÃO DECORATOR)
def verificar_admin():
    if not ADMIN_LOGADO:
        print("\n--- ACESSO NEGADO: Faça login de administrador primeiro. ---\n")
        return False
    return True
