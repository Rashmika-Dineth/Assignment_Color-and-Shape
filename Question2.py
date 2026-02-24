import cv2
import numpy as np

def blue_mask(input_path):

    # Read the image
    image = cv2.imread(input_path)

    # Convert the image to HSV color space
    hsv_image = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    # Define the lower and upper bounds for the blue color in HSV
    lower_blue = np.array([110, 50, 50])
    upper_blue = np.array([130, 255, 255])

    # Create a mask using the defined bounds
    mask = cv2.inRange(hsv_image, lower_blue, upper_blue)

    return mask

## Main function to test the blue_mask function
if __name__ == "__main__":
    input_image_path = "img/color-objects.png"  # Replace with your image path
    mask = blue_mask(input_image_path)

    # Display the original image and the mask
    original_image = cv2.imread(input_image_path)
    cv2.imshow("Original Image", original_image)
    cv2.imshow("Red Mask", mask)

    cv2.waitKey(0)
    cv2.destroyAllWindows()