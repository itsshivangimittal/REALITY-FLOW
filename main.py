
import cv2

camera = cv2.VideoCapture(0, cv2.CAP_DSHOW)

if not camera.isOpened():
    print("Camera unavailable")
    exit()

while True:

    success, frame = camera.read()

    if not success:
        print("Frame not received")
        break

    # Get image dimensions
    height, width, channels = frame.shape

    # Convert the image into grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Display image information
    cv2.putText(
        frame,
        f"Width: {width} Height: {height}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0, 255, 0),
        2
    )

    cv2.imshow("REALITY FLOW - Original", frame)
    cv2.imshow("REALITY FLOW - Grayscale", gray)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()

