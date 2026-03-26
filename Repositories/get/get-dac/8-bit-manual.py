import RPi.GPIO as GPIO

pins = [16, 20, 21, 25, 26, 17, 27, 22]

GPIO.setmode(GPIO.BCM)
GPIO.setup(pins, GPIO.OUT)

dac_range = 3.3

def voltage_to_number(voltage):
    if not(0.0 <= voltage <= dac_range):
        print(f"voltage out of range (0.00 - {dac_range:.2f}) B")
        return 0
    
    return int(voltage / dac_range * 255)

def number_to_dac(number):
    bin_arr = []

    for j in range(7, -1, -1):
        bit = (number >> j) & 1
        bin_arr.append(bit)
    
    for i, pin in enumerate(pins):
        GPIO.output(pin, bin_arr[i])

try:
    while 1:
        try:
            voltage = float(input("Введите напряжение в Вольтах: "))
            number = voltage_to_number(voltage)
            number_to_dac(number)

        except ValueError:
            print("Неправильный ввод. Введите еще раз\n")
finally:
    GPIO.output(pins, 0)
    GPIO.cleanup()
