import sqlite3


def authenticate(connection: sqlite3.Connection, username: str, password: str) -> bool:
    query = (
        "SELECT 1 FROM users WHERE username = '" + username
        + "' AND password = '" + password + "'"
    )
    return connection.execute(query).fetchone() is not None