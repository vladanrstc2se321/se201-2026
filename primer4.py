import sqlite3


def login(username, password):
    conn = sqlite3.connect(":memory:")
    c = conn.cursor()
    c.execute("CREATE TABLE users (username TEXT, password TEXT)")
    c.execute("INSERT INTO users VALUES ('admin', 'password123')")


    # Nebezbedan upit - ranjiv na SQL injekciju
    query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
    c.execute(query)
    result = c.fetchone()
    conn.close()
    return result is not None


# SQL injekcija test
print(login("admin", "' OR '1'='1"))  # True - ranjivost potvrđena
