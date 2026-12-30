def register_user(username, password):
    # Proverava validnost unosa
    if len(username) < 3 or len(password) < 8:
        return "Error: Invalid input"
    return "Registration successful"


import unittest


class TestRegisterUser(unittest.TestCase):
    def test_short_username(self):
        # Korisničko ime prekratko
        self.assertEqual(register_user("ab", "password123"), "Error: Invalid input")


    def test_short_password(self):
        # Lozinka prekratka
        self.assertEqual(register_user("username", "pass"), "Error: Invalid input")


    def test_valid_input(self):
        # Validni unosi
        self.assertEqual(register_user("username", "password123"), "Registration successful")


if __name__ == '__main__':
    unittest.main()
