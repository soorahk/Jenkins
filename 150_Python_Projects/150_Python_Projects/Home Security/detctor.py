# STANDARD LIBRARY IMPORTS
import os
import sys

# THIRD-PARTY LIBRARIES
import cv2
from send_mail import send_mail


def face_detection():

    # Capture the video feed from the default camera (typically the first camera device)
    video_capture = cv2.VideoCapture(0)

    # Load the Haar cascade classifier for face detection
    cascade_path = os.path.join(os.path.dirname(sys.argv[0]), 'haarcascade_frontalface_alt2.xml')
    face_cascade = cv2.CascadeClassifier(cascade_path)

    # Start an infinite loop to continuously capture frames from the video feed
    while True:
        # Capture each frame from the video feed
        ret, frame = video_capture.read()

        # Convert the captured frame to grayscale for face detection
        grayscale_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # Detect faces in the grayscale frame
        detected_faces = face_cascade.detectMultiScale(grayscale_frame, scaleFactor=1.3, minNeighbors=5)

        # Loop through the detected faces and draw a rectangle around each face
        for (x, y, w, h) in detected_faces:
            cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)
            send_mail(frame=frame)  # Send an email with the frame containing the detected face

        # Display the video feed with the detected faces highlighted
        cv2.imshow('Face Detection', frame)

        # Exit the loop if the user presses the 'q' key
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # Release the video capture object and close all OpenCV windows
    video_capture.release()
    cv2.destroyAllWindows()


# Call the face_detection function to start the face detection process
face_detection()
