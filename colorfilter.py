import cv2
import numpy as np

def apply_color_filter(image, filter_type):


    filtered_image = image.copy()
    if filter_type == "red_tint":
        filtered_image[:,:,1] = 0
        filtered_image[:,:,0] = 0

    elif filter_type == "blue_tint":
        filtered_image[:,:,1] = 0
        filtered_image[:,:,2] = 0

    elif filter_type == "green_tint":
        filtered_image[:,:,0] = 0
        filtered_image[:,:,2] = 0
    elif filter_type == "increased_red":
        filtered_image[:,:,2] = cv2.add(filtered_image[:,:,2],50)
    elif filter_type == "decreased_blue":
        filtered_image[:,:,2] = cv2.subtract(filtered_image[:,:,0],50)
    return filtered_image
image_path = "rename.jpg"
image = cv2.imread(image_path)
if image is None:
    print("Error Image Not Found")

else:
    filter_type = "Original"
    print("Press The FOllowing Keys To Apply Filters")
    print("r-red tint")
    print("g-green tint")
    print("b-blue tint")
    print("i- Increased red tint")
    print("d- Decreased Blue intensity")
    print("q-quit")
    while True:
        filtered_image = apply_color_filter(image, filter_type)
        cv2.imshow("filtered image", filtered_image)
        key = cv2.waitKey(0)
        if key == ord('r'):
            filter_type = "red_tint"
        elif key == ord('g'):
            filter_type = "green_tint"
        elif key == ord('b'):
            filter_type = "blue_tint"
        elif key == ord('i'):
            filter_type = "increased_red"
        elif key == ord('d'):
            filter_type = "decreased_blue"
        elif key == ord('q'):
            print("Exiting")
            break 
        else:
            print("Invalid Key Pressed")

    cv2.destroyAllWindows()