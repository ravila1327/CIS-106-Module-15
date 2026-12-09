class Car:
    def __init__(self, make, model, sticker_price):
        self.make = make
        self.model = model
        self.sticker_price = sticker_price

    def get_make(self):
        return self.make

    def get_model(self):
        return self.model

    def get_sticker_price(self):
        return self.sticker_price

    def discount_price(self):
        return self.sticker_price * 0.90


class Sportcar(Car):
    def SportWheels(self, option):
        if option == "Y":
            return 1000
        return 0

    def SportEngine(self, option):
        if option == "Y":
            return 3000
        return 0

    def SportInterior(self, option):
        if option == "Y":
            return 2000
        return 0

    def updated_price(self, wheels, engine, interior):
        return (self.discount_price()
                + self.SportWheels(wheels)
                + self.SportEngine(engine)
                + self.SportInterior(interior))


def main():
    car1 = Car("Toyota", "Camry", 30000)
    car2 = Car("Honda", "Civic", 25000)

    sportcar1 = Sportcar("Ford", "Mustang", 40000)
    sportcar2 = Sportcar("Chevrolet", "Camaro", 50000)

    print(car1.get_make(), car1.get_model())
    print("Sticker Price:", car1.get_sticker_price())
    print("Discount Price:", car1.discount_price())

    print(car2.get_make(), car2.get_model())
    print("Sticker Price:", car2.get_sticker_price())
    print("Discount Price:", car2.discount_price())

    for car in [sportcar1, sportcar2]:
        print("\n", car.get_make(), car.get_model())
        print("Sticker Price:", car.get_sticker_price())
        print("Discount Price:", car.discount_price())

        for wheels in ["Y", "N"]:
            for engine in ["Y", "N"]:
                for interior in ["Y", "N"]:
                    print(wheels, engine, interior,
                          car.updated_price(wheels, engine, interior))


main()
