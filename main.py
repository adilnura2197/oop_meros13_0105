class Game:
    def __init__(self, title, genre, size):
        self.title = title
        self.genre = genre
        self.size = size

    def play(self):
        print(f"{self.title} boshlandi")


class OnlineGame(Game):
    def __init__(self, title, genre, size, server, players):
        super().__init__(title, genre, size)
        self.server = server
        self.players = players

    def play(self):
        super().play()
        print(f"Server: {self.server}")
        print(f"O‘yinchilar soni: {self.players}")

    def connect(self):
        print("Serverga ulanmoqda")


g1 = OnlineGame("PUBG", "Battle Royale", "20GB", "Asia", 100)

g1.play()
g1.connect()
