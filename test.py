import cv2

image1 = cv2.imread("heart.jpg", -1)
image2 = cv2.imread("lungs.webp", -1)

if image1 is None:
    print("Heart image not found.")
else:
    print("Heart image size:", image1.size)
    print("Heart image shape:", image1.shape)

if image2 is None:
    print("Lungs image not found.")
else:
    print("Lungs image size:", image2.size)
    print("Heart image shape:", image2.shape)

image1 = cv2.resize(image1,(375, 600))
image2 = cv2.resize(image2,(375, 600))

dst = cv2.addWeighted( image2,0.6,image1,0.4 ,0)

cv2.imshow("Blend Images",dst)
cv2.waitKey(0)
cv2.destroyAllWindows()