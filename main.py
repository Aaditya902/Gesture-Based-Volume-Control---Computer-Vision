import cv2

from audio.volume_control import VolumeController
from vision.hand_tracking import HandTracker
from vision.utils import calculate_distance, map_to_volume
from ui.display import draw_points, draw_volume
from config import *

def main():
    cap = cv2.VideoCapture(0)

    volume_controller = VolumeController()
    hand_tracker = HandTracker(MAX_HANDS, DETECTION_CONFIDENCE, TRACKING_CONFIDENCE)

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.flip(frame, 1)

        results = hand_tracker.process(frame)
        data = hand_tracker.get_landmarks(frame, results)

        if data:
            thumb, index, hand_landmarks = data

            draw_points(frame, thumb, index)

            distance = calculate_distance(thumb, index)
            volume = map_to_volume(distance)

            volume_controller.set_volume(volume)

            draw_volume(frame, volume)
            hand_tracker.draw(frame, hand_landmarks)

        cv2.imshow("Volume Control", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()