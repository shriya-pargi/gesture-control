from utils.system_control import press_key

def trigger_shortcut(gesture):
    mapping = {
        'Pointing Up': 'up',
        'Peace': 'right',
        'Gun Sign': 'browser_home', 
        'Three Fingers': 'printscreen',
        'Fist': 'escape',
        'Thumbs Up': 'volumeup',     
        'Call Me': 'call_app'        
    }
    key = mapping.get(gesture, None)
    if key:
        press_key(key)
