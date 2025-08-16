'''

Question 2 (OOP + Event Simulation) 
In a Family House, the Mother has one wish: to see her Son succeed before age 25. 
● Create a class Person with attributes name, age, goalAchieved. 
● Extend it to Mother and Son. 
● Son struggles yearly (age increases by 1). 
● If Son reaches success, trigger a callback function celebrate() in the Mother’s class. 
● If he reaches age 25 without success, trigger prayGod() callback. 
Task: Write the simulation for the Son’s 25-year struggle, and show when the callback is 
executed. 


'''

class Person:
    def __init__(self, name, age, goalAchieved):
        self.name = name
        self.age = age
        self.goalAchieved = goalAchieved
        
class Mother(Person):

    def celebrate(self):
        print("success")
    def prayGod(self):
        print("OMG")

class Son(Person):
    def __init__(self, name,age, goalAchieved,mother):
        super().__init__(name, age, goalAchieved)
        self.mother = mother

        if self.goalAchieved and self.age < 25:
            self.mother.celebrate()
        else:
            self.mother.prayGod()

mom=Mother('kavya',45,False)

son=Son("vekant",20,True,mom)
son2=Son("vekant",27,True,mom)