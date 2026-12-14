import sqlite3

def criar_banco():
    conn = sqlite3.connect("teste.db")
    conn.execute("CREATE TABLE IF NOT EXISTS users (username TEXT, password TEXT)")
    conn.execute("DELETE FROM users")
    conn.execute("INSERT INTO users VALUES ('admin', 'senha123')")
    conn.commit()
    conn.close()

def login(usuario, senha):
    with sqlite3.connect("teste.db") as conn:
        resultado = conn.execute(
            "SELECT 1 FROM users WHERE username = ? AND password = ?",
            (usuario, senha),
        ).fetchone()
    return resultado is not None

if __name__ == "__main__":
    criar_banco()
    u = input("Usuário: ")
    s = input("Senha: ")
    print("Login OK" if login(u, s) else "Login negado")