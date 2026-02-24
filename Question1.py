import cv2
import numpy as np

def green_mask(input_path):

    # Read the image
    image = cv2.imread(input_path)

    # Convert the image to HSV color space
    hsv_image = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    # Define the lower and upper bounds for the green color in HSV
    lower_green = np.array([40, 40, 40])
    upper_green = np.array([80, 255, 255])

    # Create a mask using the defined bounds
    mask = cv2.inRange(hsv_image, lower_green, upper_green)

    return mask


## Main function to test the green_mask function
if __name__ == "__main__":
    input_image_path = "img/color-objects.png"  # Replace with your image path
    mask = green_mask(input_image_path)

    # Display the original image and the mask
    original_image = cv2.imread(input_image_path)
    cv2.imshow("Original Image", original_image)
    cv2.imshow("Green Mask", mask)

    cv2.waitKey(0)
    cv2.destroyAllWindows()