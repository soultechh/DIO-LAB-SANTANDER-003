import sqlite3

def criar_banco():
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE usuarios (id INTEGER PRIMARY KEY, username TEXT, password TEXT)")
    cursor.execute("INSERT INTO usuarios (username, password) VALUES ('admin', 'senha_super_secreta')")
    conn.commit()
    return conn

# Consulta parametrizada: os dados do usuário não são interpretados como SQL.
def login_seguro(conn, username, password):
    cursor = conn.cursor()
    cursor.execute(
        "SELECT 1 FROM usuarios WHERE username = ? AND password = ? LIMIT 1",
        (username, password),
    )
    return cursor.fetchone() is not None

if __name__ == "__main__":
    conn = criar_banco()
    user = input("Usuario: ")
    pwd = input("Senha: ")
    if login_seguro(conn, user, pwd):
        print("Acesso permitido!")
    else:
        print("Acesso negado.")