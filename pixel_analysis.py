
import cv2

# Open the default webcam.
camera = cv2.VideoCapture(0, cv2.CAP_DSHOW)

# Check whether the webcam opened successfully.
if not camera.isOpened():
    print("Camera unavailable!")
    exit()

# Keep capturing frames until the user presses Q.
while True:

    # Capture one frame from the webcam.
    success, frame = camera.read()

    # Stop if the camera fails to provide a frame.
    if not success:
        print("Frame not received!")
        break

    # Get the height, width and number of colour channels.
    height, width, channels = frame.shape

    # Calculate the coordinates of the centre of the frame.
    center_x = width // 2
    center_y = height // 2

    # Extract the original centre pixel before drawing anything.
    # OpenCV stores colour values in BGR order: Blue, Green, Red.
    pixel = frame[center_y, center_x]

    # Display the BGR values of the centre pixel in the terminal.
    print("Centre pixel (BGR):", pixel)

    # Draw a green crosshair at the centre of the camera frame.
    # (0, 255, 0) represents bright green in BGR format.
    cv2.drawMarker(
        frame,
        (center_x, center_y),
        (0, 255, 0),
        cv2.MARKER_CROSS,
        20,
        2
    )

    # Display the live camera feed with the green crosshair.
    cv2.imshow("REALITY FLOW - Pixel Analysis", frame)

    # Press Q to exit the camera window.
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release the webcam after the loop ends.
camera.release()

# Close all OpenCV display windows.
cv2.destroyAllWindows()
