class Vehicle:
    def __init__(self,name,max_speed,mileage):
        self.name=name
        self.max_speed=max_speed
        self.mileage=mileage

v=Vehicle("School bus",60,10)
print("Vehicle Name:",v.name)
print("Max Speed:",v.max_speed)
print("Mileage:",v.mileage)