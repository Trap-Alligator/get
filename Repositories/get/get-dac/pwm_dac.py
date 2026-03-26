import RPi.GPIO as GPIO

class RWM_DAC:
    def __init__(self, gpio_pin, pwm_frequency, dynamic_range, verbose=False):
        self.gpio_pin = gpio_pin
        self.dynamic_range = dynamic_range
        self.verbose = verbose

        GPIO.setmode(GPIO.BCM)
        GPIO.setup(self.gpio_pin, GPIO.OUT)

        self.pwm = GPIO.PWM(gpio_pin, pwm_frequency)
        self.pwm.start(0)

    def deinit(self):
        self.pwm.stop()
        GPIO.cleanup(self.gpio_pin)
    
    def set_voltage(self, voltage):
        if voltage < 0:
            voltage = 0
        elif voltage > self.dynamic_range:
            voltage = self.dynamic_range
        duty_cycle = (voltage / self.dynamic_range) * 100
        self.pwm.ChangeDutyCycle(duty_cycle)
        if self.verbose:
            print(f"voltage({voltage:3f}) -> duty({duty_cycle:.2f}%)")
        

if __name__ == "__main__":
    try:
        dac = RWM_DAC(12, 500, 3.290, True)

        while True:
            try:
                voltage = float(input("Введите напряжение: "))
                dac.set_voltage(voltage)
            except ValueError:
                print("Неправильный ввод. Введите еще раз\n")
    finally:
        dac.deinit()

