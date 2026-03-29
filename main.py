import cv2
import time
import autopy

from utils.hand_tracking import HandTracker
from utils.gesture_recognition import recognize_gesture
from controllers.mouse_control import MouseController
from controllers.volume_control import control_volume
from controllers.gesture_shortcuts import trigger_shortcut

def main():
    wCam, hCam = 640, 480
    frameR = 100
    pTime = 0

    cap = cv2.VideoCapture(0)
    cap.set(3, wCam)
    cap.set(4, hCam)

    screen_w, screen_h = autopy.screen.size()
    mouse = MouseController(screen_w, screen_h)
    detector = HandTracker(maxHands=1)

    volume_fixed = False
    fixed_volume = 0

    while True:
        success, img = cap.read()
        if not success:
            break
        img = cv2.flip(img, 1)
        img = detector.findHands(img)
        lmList, _ = detector.findPosition(img)

        if lmList:
            fingers = detector.fingersUp()
            pinch_length, _ = detector.findDistance(4, 8, img, draw=True)

            gesture_name = recognize_gesture(fingers, pinch_length)

            if gesture_name == 'Pointing Up':
                x, y = lmList[8][1], lmList[8][2]
                mouse.move(x, y, frameR, wCam, hCam)
                volume_fixed = False
            elif gesture_name == 'Pinch Click':
                mouse.click()
            elif gesture_name == 'Fist':
                trigger_shortcut('Fist')
            elif gesture_name == 'Thumbs Up':
                trigger_shortcut('Thumbs Up')
            elif gesture_name == 'Call Me':
                # placeholder for calling dialer app or similar
                pass
            else:
                # Control the volume if fingers 1 and 2 down (Fist or Pinch)
                if fingers[1] == 0 and fingers[2] == 0:
                    if not volume_fixed:
                        fixed_volume = control_volume(pinch_length)
                        volume_fixed = True
                else:
                    volume_fixed = False

            vol_display = fixed_volume if volume_fixed else control_volume(pinch_length)
            
            cv2.putText(img, f'Gesture: {gesture_name}', (10, 450),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)
            cv2.putText(img, f'Volume: {vol_display}%', (10, 480),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)

        cTime = time.time()
        fps = 1 / (cTime - pTime) if (cTime - pTime) > 0 else 0
        pTime = cTime
        cv2.putText(img, f'FPS: {int(fps)}', (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)

        cv2.imshow("Gesture Control", img)
        if cv2.waitKey(1) & 0xFF == 27:
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
