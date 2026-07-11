import cv2

image =cv2.imread('images.jpg', -1)


if  image is None:
    print("image is not found")

else:
 print("Image size :",image.size)
 print("image shape :",image.shape)
 print( "image data type:",image.dtype)

 b,g ,r =cv2.split(image)
 image = cv2.merge((b,g,r))
 cv2.imshow("original lungs image",image)
 cv2.waitKey(0)
 cv2.destroyAllWindows()

 


 


















 


