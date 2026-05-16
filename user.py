class User:
    def __init__(self, username, role):
        self.username = username
        self.role = role

    def login(self):
        print(f"{self.username} berhasil login sebagai {self.role}")

    def display_menu(self):
        print("Menu user")