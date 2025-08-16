'''

Q1: Family Fight Simulation with Inheritance & Polymorphism
Design a system where multiple family members (e.g., Father, Mother, Son, Daughter) can get
into arguments. Each member has:
● A role (father, mother, child).
● A fight style (shout, silent treatment, logical reasoning, ignore).
Using OOP concepts (inheritance, polymorphism):

1. Create a base class FamilyMember with method fight().

2. Implement subclasses (Father, Mother, Son, Daughter) overriding fight() with
unique behaviors.

3. Add a method resolveConflict() where two family members interact and their
fighting styles decide the outcome.
�
�
 Question: How will you design classes so that adding a new family member type (e.g.,
GrandFather) does not require changing existing code but only adding a new subclass?


'''

from abc import ABC, abstractmethod

class FamilyMember(ABC):

    def __init__(self, memberName,role,fight_style):
        self.memberName = memberName
        self.role = role
        self.fight_style = fight_style

    @abstractmethod
    def fight(self):
        pass

    @staticmethod
    def resolveConflict(member1,member2):
        fight_power ={
            "logical reasoning": 4,
            "ignore": 3,
            "silent treatment": 2,
            "shout": 1
        }

        print(f"fight between {member1.memberName.capitalize()} ({member1.role}) and {member2.memberName.capitalize()} ({member2.role}) ")
        member1.fight()
        member2.fight()

        power1 = fight_power.get(member1.fight_style)
        power2 = fight_power.get(member2.fight_style)

        if power1 > power2:
            print(f"{member1.memberName} wins the argument.")
        elif power2 > power1:
            print(f"{member2.memberName} wins the argument.")
        else:
            print("It's a draw")


class Father(FamilyMember):
    def __init__(self, memberName, fight_style="logical reasoning"):
        super().__init__(memberName, "father", fight_style)

    def fight(self):
        print(f"{self.memberName} ({self.role}) is fighting by {self.fight_style}.")

class Mother(FamilyMember):
    def __init__(self, memberName, fight_style="ignore"):
        super().__init__(memberName, "mother", fight_style)

    def fight(self):
        print(f"{self.memberName} ({self.role}) is fighting by {self.fight_style}.")


class Son(FamilyMember):
    def __init__(self, memberName, fight_style="shout"):
        super().__init__(memberName, "son", fight_style)

    def fight(self):
        print(f"{self.memberName} ({self.role}) is fighting by {self.fight_style}.")

class Daughter(FamilyMember):
    def __init__(self, memberName, fight_style="silent treatment"):
        super().__init__(memberName, "Daughter", fight_style)

    def fight(self):
        print(f"{self.memberName} ({self.role}) is fighting by {self.fight_style}.")

class GrandFather(FamilyMember):
    def __init__(self, memberName, fight_style="shout"):
        super().__init__(memberName, "Grand father", fight_style)

    def fight(self):
        print(f"{self.memberName} ({self.role}) is fighting by {self.fight_style}.")

if __name__ == "__main__":
    father = Father("John", "shout")
    mother = Mother("Jane", "logical reasoning")
    son = Son("Mike", "ignore")
    daughter = Daughter("Anna", "silent treatment")
    grandfather = GrandFather("George", "logical reasoning")

    # Test fights
    father.fight()
    mother.fight()

    # Resolve conflicts
    FamilyMember.resolveConflict(father, mother)
    FamilyMember.resolveConflict(son, daughter)
    FamilyMember.resolveConflict(grandfather, father)
