import r2r_dac as r2r
import signal_generator as sg
import time

amplitude = 3.2
signal_freq = 10
sampling_freq = 1000

dac = r2r.R2R_DAC([16, 20, 21, 25, 26, 17, 27, 22], 3.2, verbose=False)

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

