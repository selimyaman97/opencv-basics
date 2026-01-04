import cv2 as cv
import numpy as np

img = cv.imread("media/image.jpg")

blank = np.zeros(img.shape[:2], dtype="uint8")

mask = cv.circle(blank, (img.shape[1]//2, img.shape[0]//2), 200, 255, -1)
cv.imshow("Mask", mask)

masked_img = cv.bitwise_and(img, img, mask=mask)
cv.imshow("Masked Img", masked_img)

rectangle = cv.rectangle(blank.copy(), (30,30), (370,370), 255, -1)
circle = cv.circle(blank.copy(), (200,200), 200, 255, -1)
bitwise_and = cv.bitwise_and(rectangle, circle)

new_masked_img = cv.bitwise_and(img, img, mask=bitwise_and)
cv.imshow("New Masked Img", new_masked_img)

cv.waitKey(0)