class Parrot:
    species='bird'
    def __init__(self,name,age):
        self.name=name
        self.age=age
blu=Parrot("Mittu",10)
cocktail=Parrot("Chotu",15)
print("Mittu is a :" + blu.__class__.species)
print("Chotu is a :" + cocktail.__class__.species)
print("Cocktail's name is " + cocktail.name + " and it is " + str(cocktail.age) + " years old")
print("Blu's name is " + blu.name + " and it is " + str(blu.age) + " years old")