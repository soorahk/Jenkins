import cv2
import numpy as np
from PIL import ImageGrab
import time

def capture_screen():
    # Define the codec and create VideoWriter object
    codec = cv2.VideoWriter_fourcc(*'XVID')
    timestamp = int(round(time.time() * 1000))
    filename = '{}.avi'.format(timestamp)
    video_writer = cv2.VideoWriter(filename, codec, 5.0, (1920, 1080))

    print(f"Recording started. The video will be saved as '{filename}'")

    while True:
        # Capture the screen
        screenshot = ImageGrab.grab()
        # Convert screenshot to a NumPy array
        screenshot_np = np.array(screenshot)
        # Convert the color from BGR to RGB
        frame = cv2.cvtColor(screenshot_np, cv2.COLOR_BGR2RGB)
        # Display the frame in a window
        cv2.imshow("Screen Recorder", frame)
        # Write the frame to the video file
        video_writer.write(frame)

        # Check for the 'Esc' key to stop recording
        if cv2.waitKey(1) == 27:
            print("Recording stopped.")
            break

    # Release the VideoWriter object and close all OpenCV windows
    video_writer.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    capture_screen()
