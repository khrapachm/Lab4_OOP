import Car as c

def fuel_empty_handler(sender, args):
    print(f" [СИСТЕМНЕ СПОВІЩЕННЯ]")
    print(f" Час: {args.timestamp}")
    print(f" Джерело: Автомобіль '{sender.model}'")
    print(f" Повідомлення: {args.message}")
    print(f" Рівень пального: {args.current_fuel} л.")

my_car = c.Car(model="BMW X5", fuel_capacity=60)

my_car.add_out_of_fuel_listener(fuel_empty_handler)

my_car.current_fuel = 5 
my_car.start_movement()
my_car.move(20) 
my_car.move(40)