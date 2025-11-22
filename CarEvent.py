import time

class CarEventArgs:
    def __init__(self, message, current_fuel):
        self.message = message
        self.current_fuel = current_fuel
        self.timestamp = time.strftime("%H:%M:%S")