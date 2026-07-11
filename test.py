import cv2
from matplotlib import pyplot 

image =cv2.imread("lungs.webp", -1)

pyplot.imshow(image)
pyplot.title("lungs image")
pyplot.show()


cv2.waitKey(0)
cv2.destroyAllWindows()