#Vehicle Management System
class Vehicle:
    def __init__(self,Brand_name,Model_name):
        self.Brand_name = Brand_name
        self.Model_name = Model_name
    def display_vehicle_details(self):
        print(f"BRAND NAME : {self.Brand_name}")
        print(f"MODEL  NAME : {self.Model_name}")
class Car(Vehicle):
    def __init__(self,Brand_name,Model_name,Fuel_type,no_of_seats):
        super().__init__(Brand_name,Model_name)
        self.Fuel_type = Fuel_type
        self.no_of_seats = no_of_seats
    def display_car_details(self):
        self.display_vehicle_details()
        print(f" FUEL TYPE : {self.Fuel_type}")
        print(f" NO OF SEATS : {self.no_of_seats}")
class Bike(Vehicle):
    def __init__(self,Brand_name,Model_name,Engine_capacity,mileage):
        super().__init__(Brand_name,Model_name)
        self.Engine_capacity = Engine_capacity
        self.mileage = mileage
    def display_bike_details(self):
        self.display_vehicle_details()
        print(f" ENGINE CAPACITY : {self.Engine_capacity}")
        print(f" MILEAGE  : {self.mileage}")
object1 = Car("TOYOTA","INNOVA HYCROSS FLEXFUEL","2.5 LTRES","8 SEATER")
object2 = Bike("YAMAHA","RX100","2LITRES","5 KM")
object1.display_car_details()
object2.display_bike_details()
