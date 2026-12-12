import sqlite3
import unittest

from app import authenticate


class AuthenticateTests(unittest.TestCase):
    def setUp(self) -> None:
        self.connection = sqlite3.connect(":memory:")
        self.connection.execute(
            "CREATE TABLE users (username TEXT NOT NULL, password TEXT NOT NULL)"
        )
        self.connection.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            ("aluna", "senha-de-laboratorio"),
        )

    def tearDown(self) -> None:
        self.connection.close()

    def test_accepts_matching_credentials(self) -> None:
        self.assertTrue(authenticate(self.connection, "aluna", "senha-de-laboratorio"))

    def test_rejects_wrong_password(self) -> None:
        self.assertFalse(authenticate(self.connection, "aluna", "incorreta"))

    def test_treats_punctuation_as_username_data(self) -> None:
        self.connection.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            ("ana'paula", "outra-senha"),
        )
        self.assertTrue(authenticate(self.connection, "ana'paula", "outra-senha"))
        self.assertFalse(authenticate(self.connection, "nao-existe'", "outra-senha"))


if __name__ == "__main__":
    unittest.main()