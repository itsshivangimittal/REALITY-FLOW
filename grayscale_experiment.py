
import cv2

# Open the default webcam.
camera = cv2.VideoCapture(0, cv2.CAP_DSHOW)

# Check whether the webcam opened successfully.
if not camera.isOpened():
    print("Camera unavailable!")
    exit()

# Continuously capture frames from the webcam.
while True:

    # Read the current frame from the camera.
    success, frame = camera.read()

    # Stop if a frame could not be captured.
    if not success:
        print("Frame not received!")
        break

    # Convert the original BGR colour frame into grayscale.
    # Each pixel now has one intensity value instead of three colour values.
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Display the original colour camera feed.
    cv2.imshow("REALITY FLOW - Original Colour", frame)

    # Display the grayscale version of the same frame.
    cv2.imshow("REALITY FLOW - Grayscale", gray)

    # Press Q to close both windows.
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release the webcam.
camera.release()

# Close all OpenCV windows.
cv2.destroyAllWindows()
