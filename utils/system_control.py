import pyautogui
from ctypes import cast, POINTER
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume

devices = AudioUtilities.GetSpeakers()
interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
volume = cast(interface, POINTER(IAudioEndpointVolume))
minVol, maxVol = volume.GetVolumeRange()[:2]

def set_volume(level):
    vol = level * (maxVol - minVol) + minVol
    volume.SetMasterVolumeLevel(vol, None)

def get_volume_percent():
    currentVol = volume.GetMasterVolumeLevel()
    volPercent = int(((currentVol - minVol) / (maxVol - minVol)) * 100)
    return volPercent

def mouse_move(x, y):
    pyautogui.moveTo(x, y)

def mouse_click():
    pyautogui.click()

def press_key(key):
    pyautogui.press(key)
