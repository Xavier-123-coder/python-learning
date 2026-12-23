class Player:

    def __init__(self, username ,score):
        self.username = username
        self.score = score

    def add_points(self, new_score):
        self.score += new_score

    def change_username(self, new_username):
        self.username = new_username

    def display_profile(self):
        print(f"Here is your desired username {self.username}")
        print(f"Here is your current score {self.score}\n")

player_one = Player("Xavier", 100)
player_two = Player("Tyler", 200)

player_one.add_points(50)
player_one.change_username("Sam")

player_one.display_profile()
player_two.display_profile()