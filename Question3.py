import cv2
import numpy as np

def red_mask(input_path):

    # Read the image
    image = cv2.imread(input_path)

    # Convert the image to HSV color space
    hsv_image = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    # Define the lower and upper bounds for the RED 1 color in HSV
    lower_red1 = np.array([0, 50, 50])
    upper_red1 = np.array([10, 255, 255])

    # Define the lower and upper bounds for the RED 2 color in HSV
    lower_red2 = np.array([160, 50, 50])
    upper_red2 = np.array([179, 255, 255])

    # Create a mask using the defined bounds
    mask = cv2.inRange(hsv_image, lower_red1, upper_red1) | cv2.inRange(hsv_image, lower_red2, upper_red2)

    return mask


## Main function to test the red_mask function
if __name__ == "__main__":
    input_image_path = "img/color-objects.png"  # Replace with your image path
    mask = red_mask(input_image_path)

    # Display the original image and the mask
    original_image = cv2.imread(input_image_path)
    cv2.imshow("Original Image", original_image)
    cv2.imshow("Red Mask", mask)

    cv2.waitKey(0)
    cv2.destroyAllWindows()