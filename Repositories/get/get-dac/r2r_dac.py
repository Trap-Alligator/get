import RPi.GPIO as GPIO

class R2R_DAC:
    def __init__(self, gpio_bits, dac_range, verbose=False):
        self.gpio_bits = gpio_bits
        self.dac_range = dac_range
        self.verbose = verbose

        GPIO.setmode(GPIO.BCM)
        GPIO.setup(self.gpio_bits, GPIO.OUT, initial=0)

    def deinit(self):
        GPIO.output(self.gpio_bits, 0)
        GPIO.cleanup()

    def voltage_to_number(self, voltage):
        return int(voltage / self.dac_range * 255)
    
    def set_number(self, number):
        bin_arr = []

        for j in range(7, -1, -1):
            bit = (number >> j) & 1
            bin_arr.append(bit)
    
        for i, pin in enumerate(self.gpio_bits):
            GPIO.output(pin, bin_arr[i])
        
        if self.verbose:
            print(f"set_number({number:3d}) -> bin arr:{bin_arr}")
    
    def set_voltage(self, voltage):
        number = self.voltage_to_number(voltage)

        self.set_number(number)
        if self.verbose:
            print(f"set_voltage({voltage:3d}) -> number:{number}")
        return number

if __name__ == "__main__":
    try:
        dac = R2R_DAC([16, 20, 21, 25, 26, 17, 27, 22], 3.183, True)

        while True:
            try:
                voltage = float(input("Введите напряжение: "))
                dac.set_voltage(voltage)
            except ValueError:
                print("Неправильный ввод. Введите еще раз\n")
    finally:
        dac.deinit()

