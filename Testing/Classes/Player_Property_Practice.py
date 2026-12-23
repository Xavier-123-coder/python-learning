class Player:

    def __init__(self, username, score=0):
        self.username = username
        self.score = score

    @property
    def score(self):
        return self._score

    @score.setter
    def score(self, new_score):
        print("Started Setting")

        if new_score < 0:
            raise ValueError("Invalid Score")

        self._score = new_score

player_one = Player("Xavier", 100)

player_one.score = 250

try:
    player_one.score = -50
except ValueError as error:
    print(error)

print(player_one.score)