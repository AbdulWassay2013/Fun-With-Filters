import cv2
import numpy as np

def apply_color(image,filter_type):
    #apply the specified color filter
    #create a copy of the image
    filter_image = image.copy()
    if filter_type == "red_tint":
        #remove blue and green channels
        filter_image[:,:,1] = 0 #green channel to 0        
        filter_image[:,:,0] = 0 #blue channel to 0
    elif filter_type == "blue_tint":
        #remove red and green channels
        filter_image[:,:,1] = 0 #green channel to 0        
        filter_image[:,:,2] = 0 #red channel to 0
    elif filter_type == "green_tint":
        #remove blue and green channels
        filter_image[:,:,0] = 0 #blue channel to 0        
        filter_image[:,:,2] = 0 #red channel to 0
    elif filter_type == "increase_red":
        filter_image[:,:,2] = cv2.add(filter_image[:,:,2],50) #increase red channel
    elif filter_type == "decrease_blue":
        filter_image[:,:,0] = cv2.subtract(filter_image[:,:,0],50) #decrease blue channel
    return filter_image
#load the image
image_path = "example (1) (1).jpg"
image  = cv2.imread(image_path)

if image is None:
    print("Error")
else:
    filter_type = "Original" #default filter type
    print("Press the following Keys")
    print("r-Red tint")
    print("b-blue tint")
    print("g-Green tint")
    print("i-Increase Red intensity")
    print("d-Decrease blue intensity")
    print("q-Quit")
    while True:
        #apply the selected filter
        filter_image = apply_color(image,filter_type)
        #display the filtered image
        cv2.imshow("filtered image",filter_image)
        #wait for key press
        key = cv2.waitKey(0) & 0xFF

        #map key presses to filter
        if key == ord("r"):
            filter_type = "red_tint"
        elif key == ord("b"):
            filter_type = "blue_tint"
        elif key == ord("g"):
            filter_type = "green_tint"
        elif key == ord("i"):
            filter_type = "increase_red"
        elif key == ord("d"):
            filter_type = "decrease_blue"
        elif key == ord("q"):
            print("Exiting")
            break
        else:
            print("Invalid Key. Please Use r,b,g,i,d,q")
cv2.destroyAllWindows()
