import mediapipe as mp
import cv2

class HandTracker:
    def __init__(self, max_hands=1, det_conf=0.7, track_conf=0.7):
        self.mp_hands = mp.solutions.hands
        self.mp_draw = mp.solutions.drawing_utils

        self.hands = self.mp_hands.Hands(
            max_num_hands=max_hands,
            min_detection_confidence=det_conf,
            min_tracking_confidence=track_conf
        )

    def process(self, frame):
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        return self.hands.process(rgb_frame)

    def get_landmarks(self, frame, results):
        if not results.multi_hand_landmarks:
            return None

        hand_landmarks = results.multi_hand_landmarks[0]
        landmarks = hand_landmarks.landmark

        h, w, _ = frame.shape

        thumb = (int(landmarks[4].x * w), int(landmarks[4].y * h))
        index = (int(landmarks[8].x * w), int(landmarks[8].y * h))

        return thumb, index, hand_landmarks

    def draw(self, frame, hand_landmarks):
        self.mp_draw.draw_landmarks(
            frame,
            hand_landmarks,
            self.mp_hands.HAND_CONNECTIONS
        )