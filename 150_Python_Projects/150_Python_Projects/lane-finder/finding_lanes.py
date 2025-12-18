import cv2
import numpy as np


def create_line_points(image, line_params):
    """Generate line points from slope and intercept."""
    slope, intercept = line_params
    y1 = image.shape[0]  # Bottom of the image
    y2 = int(y1 * 3 / 5)  # Slightly above the middle
    x1 = int((y1 - intercept) / slope)
    x2 = int((y2 - intercept) / slope)
    return [[x1, y1, x2, y2]]


def compute_average_slope_intercept(image, lines):
    """Compute the average slope and intercept of detected lines."""
    left_lines = []
    right_lines = []

    if lines is None:
        return None

    for line in lines:
        for x1, y1, x2, y2 in line:
            fit_params = np.polyfit((x1, x2), (y1, y2), 1)
            slope = fit_params[0]
            intercept = fit_params[1]
            if slope < 0:  # y is reversed in image
                left_lines.append((slope, intercept))
            else:
                right_lines.append((slope, intercept))

    # Average slope and intercept for left and right lines
    left_avg = np.mean(left_lines, axis=0) if left_lines else None
    right_avg = np.mean(right_lines, axis=0) if right_lines else None

    # Generate lines based on averaged parameters
    left_line = create_line_points(image, left_avg) if left_avg is not None else None
    right_line = create_line_points(image, right_avg) if right_avg is not None else None

    return [left_line, right_line] if left_line and right_line else []


def apply_canny_edge_detection(image):
    """Apply Canny edge detection to the image."""
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    blurred_image = cv2.GaussianBlur(gray_image, (5, 5), 0)
    canny_image = cv2.Canny(blurred_image, 50, 150)
    return canny_image


def highlight_lines(image, lines):
    """Draw lines on an image."""
    line_image = np.zeros_like(image)
    if lines is not None:
        for line in lines:
            for x1, y1, x2, y2 in line:
                cv2.line(line_image, (x1, y1), (x2, y2), (255, 0, 0), 10)
    return line_image


def define_region_of_interest(canny_image):
    """Define and apply a region of interest mask."""
    height = canny_image.shape[0]
    width = canny_image.shape[1]
    mask = np.zeros_like(canny_image)

    # Define the region of interest as a triangular mask
    triangle = np.array([[
        (200, height),
        (550, 250),
        (1100, height),
    ]], np.int32)

    cv2.fillPoly(mask, triangle, 255)
    masked_image = cv2.bitwise_and(canny_image, mask)
    return masked_image


# Load and process the video
video_capture = cv2.VideoCapture("test2.mp4")

while video_capture.isOpened():
    ret, frame = video_capture.read()
    if not ret:
        break

    edge_image = apply_canny_edge_detection(frame)
    roi_image = define_region_of_interest(edge_image)
    detected_lines = cv2.HoughLinesP(roi_image, 2, np.pi / 180, 100, np.array([]), minLineLength=40, maxLineGap=5)
    averaged_lines = compute_average_slope_intercept(frame, detected_lines)
    line_overlay = highlight_lines(frame, averaged_lines)
    final_output = cv2.addWeighted(frame, 0.8, line_overlay, 1, 1)

    cv2.imshow("Lane Detection", final_output)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

video_capture.release()
cv2.destroyAllWindows()
