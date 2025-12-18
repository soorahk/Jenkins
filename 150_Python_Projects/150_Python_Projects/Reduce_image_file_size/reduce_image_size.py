# Import the OpenCV library for image processing
import cv2


def resize_image(input_path, output_path, scale_factor):
    """
    Resizes the image from input_path and saves it to output_path.

    :param input_path: Path to the input image file.
    :param output_path: Path where the resized image will be saved.
    :param scale_factor: Factor by which to scale down the image.
    """
    # Load the image from the specified file
    image = cv2.imread(input_path)

    if image is None:
        print(f"Error: Unable to load image at {input_path}")
        return

    print(f"Original image shape: {image.shape}")

    # Calculate the dimensions of the resized image
    new_width = int(image.shape[1] / scale_factor)
    new_height = int(image.shape[0] / scale_factor)
    new_dimensions = (new_width, new_height)

    # Resize the image
    resized_image = cv2.resize(image, new_dimensions, interpolation=cv2.INTER_AREA)
    print(f"Resized image shape: {resized_image.shape}")

    # Display the resized image
    cv2.imshow("Resized Image", resized_image)
    cv2.waitKey(500)
    cv2.destroyAllWindows()

    # Save the resized image to the specified file
    cv2.imwrite(output_path, resized_image)
    print(f"Resized image saved as {output_path}")


# Define input and output paths and scale factor
input_image_path = 'input.jpg'
output_image_path = 'resized_output_image.jpg'
scale_factor = 5

# Call the function to resize the image
resize_image(input_image_path, output_image_path, scale_factor)
