import numpy as np
from utils.system_control import set_volume

def control_volume(pinch_length, min_len=15, max_len=220):
    vol = np.interp(pinch_length, [min_len, max_len], [1, 0])
    vol = max(0, min(vol, 1))
    set_volume(vol)
    return int(vol * 100)
