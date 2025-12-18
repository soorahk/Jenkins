import pyautogui
import time


def draw_spiral_pattern(initial_distance, step_size):
    """Draws a square spiral pattern with decreasing distance."""
    current_distance = initial_distance

    while current_distance > 0:
        # Draw right line
        pyautogui.dragRel(current_distance, 0, duration=0.1)

        # Decrease distance
        current_distance -= step_size

        # Draw downward line
        pyautogui.dragRel(0, current_distance, duration=0.1)

        # Draw left line
        pyautogui.dragRel(-current_distance, 0, duration=0.1)

        # Decrease distance
        current_distance -= step_size

        # Draw upward line
        pyautogui.dragRel(0, -current_distance, duration=0.1)


if __name__ == "__main__":
    # Wait time to switch to the Paint application
    time.sleep(10)

    # Click to ensure the Paint application is active
    pyautogui.click()

    # Initial distance and step size for the spiral pattern
    initial_distance = 250
    step_size = 5

    # Draw the spiral pattern
    draw_spiral_pattern(initial_distance, step_size)
