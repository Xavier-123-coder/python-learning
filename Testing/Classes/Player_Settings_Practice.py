class Player:

    def __init__(self,username):
        self.username = username
        self.settings = {"theme": "default", "sound": True}

    def change_setting(self,new_name, new_value):
        self.settings[new_name] = new_value

player_one = Player("Xavier")
player_two = Player("Tyler")

player_one.settings["theme"] = "dark"
player_one.settings["sound"] = False

player_two.settings["theme"] = "light"

player_one.change_setting("night", True)
player_two.change_setting("night", False)

print(player_one.settings)
print(player_two.settings)

print(player_two.settings is player_one.settings)