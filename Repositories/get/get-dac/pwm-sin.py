import pwm_dac as pwm
import signal_generator as sg
import time

amplitude = 3.2
signal_freq = 10
sampling_freq = 1000


dac = pwm.RWM_DAC(12, 500, 3.290, True)

try:
    t = 0
    period = 1.0 / sampling_freq
    
    while True:

        norm_val = sg.get_sin_wave_amplitude(signal_freq, t)
        dac.set_voltage(norm_val * amplitude)
        
        time.sleep(period)
        t += period
        
except KeyboardInterrupt:
    print("\nОстановка...")
finally: 
    dac.deinit()