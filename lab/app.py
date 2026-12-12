import sqlite3


def authenticate(connection: sqlite3.Connection, username: str, password: str) -> bool:
    row = connection.execute(
        "SELECT 1 FROM users WHERE username = ? AND password = ?",
        (username, password),
    ).fetchone()
    return row is not None