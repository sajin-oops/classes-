class Pubg:
    def __init__(self,name,health,jump):
        self.name = name
        self.health = health
        self.jump = jump
    def introduce(self):
        print(f"{self.name} has {self.health} health ")
    def current_status(self):
        print(f"The player {self.name} is currently {self.jump}")
    def take_damage(self,amount):
class Power(Pubg):
    def __init__(self,name,health,jump,hide,step_down,step_up,run):
        super().__init__(name,health,jump)
        self.hide = hide
        self.step_down = step_down
        self.step_up = step_up
        self.run = run
class Attack(Pubg):
    def __init__(self,name,health,jump,trigger):
        super().__init__(name,health,jump)
        self.trigger = trigger
    