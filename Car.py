import CarEvent as c

class Car:
    def __init__(self, model, fuel_capacity):
        self.model = model
        self.fuel_capacity = fuel_capacity
        self.current_fuel = fuel_capacity
        self.is_moving = False
        
        # список функцій, які треба викликати.
        self._on_out_of_fuel_subscribers = []

    def add_out_of_fuel_listener(self, func):
        #метод для підписки на подію
        self._on_out_of_fuel_subscribers.append(func)

    def _trigger_out_of_fuel(self, args):
        for handler in self._on_out_of_fuel_subscribers:
            handler(self, args)

    def refuel(self, amount):
        self.current_fuel = min(self.current_fuel + amount, self.fuel_capacity)
        print(f"[{self.model}] Заправлено. Паливо: {self.current_fuel} л.")

    def start_movement(self):
        if self.current_fuel > 0:
            self.is_moving = True
            print(f"[{self.model}] Двигун запущено. Початок руху.")
        else:
            print(f"[{self.model}] Неможливо почати рух: немає пального.")

    def move(self, kilometers, consumption_per_km=0.1):
        if not self.is_moving:
            print(f"[{self.model}] Спочатку запустіть двигун!")
            return

        fuel_needed = kilometers * consumption_per_km
        print(f"[{self.model}] Спроба проїхати {kilometers} км (потрібно {fuel_needed:.1f} л)...")

        if self.current_fuel >= fuel_needed:
            self.current_fuel -= fuel_needed
            print(f"[{self.model}] Проїхали {kilometers} км. Залишок: {self.current_fuel:.1f} л.")
        else:
            # паливо закінчується під час рухуа:
            traveled = self.current_fuel / consumption_per_km
            self.current_fuel = 0
            self.is_moving = False
            print(f"[{self.model}] Проїхали лише {traveled:.1f} км. Двигун заглох.")
            
            # аргументи події
            args = c.CarEventArgs("Увага! Бак порожній під час руху!", self.current_fuel)
            # виклик обробників
            self._trigger_out_of_fuel(args)

    def stop_movement(self):
        self.is_moving = False
        print(f"[{self.model}] Рух завершено.")