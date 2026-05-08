import cv2
import mediapipe as mp
import time

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils
hands = mp_hands.Hands(max_num_hands=2, min_detection_confidence=0.7)

cap = cv2.VideoCapture(0)   # try 1 or 2 if 0 doesn't open your webcam
cap.set(3, 1280)
cap.set(4, 720)


def main():
    while True:
        success, img = cap.read()

        attempt = 0
        while not success and attempt < 5:
            time.sleep(0.2)
            success, img = cap.read()
            attempt += 1

        if not success:
            print("Failed to read frame")
            break

        img = cv2.flip(img, 1)

        # actually run hand detection
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        results = hands.process(img_rgb)

        if results.multi_hand_landmarks:
            for hand_lms in results.multi_hand_landmarks:
                mp_draw.draw_landmarks(img, hand_lms, mp_hands.HAND_CONNECTIONS)

        cv2.imshow("image", img)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()