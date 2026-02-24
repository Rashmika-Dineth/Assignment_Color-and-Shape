import cv2
import numpy as np

def round_mask(input_path):
    # Read image
    img = cv2.imread(input_path)
    
    # Convert to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Setup SimpleBlobDetector parameters
    params = cv2.SimpleBlobDetector_Params()

    # Filter by Circularity (important for round objects)
    params.filterByCircularity = True
    params.minCircularity = 0.8
    params.filterByArea = False

    # Create detector
    detector = cv2.SimpleBlobDetector_create(params)

    # Detect blobs
    keypoints = detector.detect(img)

    # Create empty mask
    mask = np.zeros(gray.shape, dtype=np.uint8)

    # Draw filled circles for each detected blob
    for keypoint in keypoints:
        x = int(keypoint.pt[0])
        y = int(keypoint.pt[1])
        r = int(keypoint.size / 2)
        cv2.circle(mask, (x, y), r, 255, -1)

    return mask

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

def round_green_mask(input_path):
    round_mask_result = round_mask(input_path)
    green_mask_result = green_mask(input_path)
    
    # Combine the round mask and the green mask
    combined_mask = cv2.bitwise_and(round_mask_result, green_mask_result)
    
    return combined_mask    


## Main function to test the red_mask function
if __name__ == "__main__":
    input_image_path = "img/color-objects.png"  # Replace with your image path
    mask = round_green_mask(input_image_path)

    # Display the original image and the mask
    original_image = cv2.imread(input_image_path)
    cv2.imshow("Original Image", original_image)
    cv2.imshow("Circles", mask)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    
