
import cv2
image=cv2.imread("elephant.jpg")
gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY) 
cv2.imwrite("elephant_gray.jpg", gray_image)

