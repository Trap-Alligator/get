import numpy as np
import time

def get_sin_wave_amplitude(freq, t):
    old_sin = np.sin(2 * np.pi * freq * t)

    shifted = old_sin + 1

    normalized = shifted / 2

    return normalized 

def wait_for_sampling_period(sampling_frequency):
    sampling_period = 1.0 / sampling_frequency
    time.sleep(sampling_period)