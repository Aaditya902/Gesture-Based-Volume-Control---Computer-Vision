import cv2

def draw_points(frame, p1, p2):
    cv2.circle(frame, p1, 10, (255, 0, 0), -1)
    cv2.circle(frame, p2, 10, (255, 0, 0), -1)
    cv2.line(frame, p1, p2, (0, 255, 0), 3)


def draw_volume(frame, volume):
    cv2.putText(
        frame,
        f'Volume: {int(volume * 100)}%',
        (10, 50),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )