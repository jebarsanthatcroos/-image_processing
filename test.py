import cv2
import numpy as np

image = cv2.imread('images.jpg', -1) 

 
cv2.imshow("Image",image)

k = cv2.waitKey(0) 
if k == 27: 
    cv2.destroyAllWindows()
elif k == ord('s'):
 cv2.imwrite('images.webp', image)

