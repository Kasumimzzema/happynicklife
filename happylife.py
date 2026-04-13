class House:
    def __init__(self):
        self.food = 30
        self.mess = 0

class Friend:
    def __init__(self, name):
        self.name = name

    def hang_out(self, human):
        human.happiness += 15
        human.satiety -= 5
        print(human.name, " is spending time with ", self.name)

class Job:
    def __init__(self, name, salary, happiness_loss):
        self.name = name
        self.salary = salary
        self.happiness_loss = happiness_loss

class Human:
    def __init__(self, name, job):
        self.name = name
        self.money = 50
        self.satiety = 50
        self.happiness = 50
        self.home = House()
        self.job = job

    def eat(self):
        if self.home.food >= 10:
            self.home.food -= 10
            self.satiety += 15
            print(self.name, " ate at home ")
        else:
            print("No food at home")

    def work(self):
        self.money += self.job.salary
        self.happiness -= self.job.happiness_loss
        self.satiety -= 10
        print(self.name, " worked at ", self.job.name)

    def chill(self):
        self.happiness += 10
        self.satiety -= 5
        self.home.mess += 5
        print(self.name, " is resting ")
        
    def meet_friend(self, friend):
        friend.hang_out(self)
        self.happiness += 20
        self.home.mess += 10
        print(self.name, " is happy with friend" )

    def clean_home(self):
        self.home.mess = 0
        self.happiness -= 5
        print(self.name, " cleaned the house ")

    def buy_food(self):
        if self.money >= 20:
            self.money -= 20
            self.home.food += 20
            print(self.name, " bought food ")
        else:
            print("No money for food")

    def status(self):
        print("Name: ", self.name)
        print("Money ", self.money)
        print("Satiety ", self.satiety)
        print("Happiness: ", self.happiness)
        print("Food at home: ", self.home.food)
        print("Mess at home: ", self.home.mess)

    def is_alive(self):
        if self.satiety <= 0:
            print(self.name, "Is too hungry")
            return False
        if self.happiness <= 0:
            print(self.name, " is too sad ")
            return False
        return True
    
my_job = Job("Python Developer", 30, 10)
nick = Human("Nick", my_job)
john = Friend("John")
nick.meet_friend(john)
nick.status()
nick.work()
nick.eat()
nick.chill()
nick.clean_home()
nick.buy_food()
nick.status()
print(nick.is_alive())