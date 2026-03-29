def recognize_gesture(fingers, pinch_distance=None):
    if fingers == [0,1,0,0,0]:
        return 'Pointing Up'
    if fingers == [1,1,0,0,0]:
        return 'Gun Sign'
    if fingers == [0,1,1,0,0]:
        return 'Peace'
    if fingers == [1,1,1,0,0]:
        return 'Three Fingers'
    if fingers == [1,0,0,0,0]:
        return 'Thumbs Up'
    if fingers == [0,0,0,0,0]:
        return 'Fist'
    if fingers == [1,1,1,1,1]:
        return 'Open Palm'
    if fingers == [1,0,0,0,1]:
        return 'Call Me'
    if fingers == [0,1,1,0,0] and pinch_distance is not None and pinch_distance < 40:
        return 'Pinch Click'
    return 'Unknown'
