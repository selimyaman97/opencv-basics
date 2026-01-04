import cv2 as cv
import matplotlib.pyplot as plt

img = cv.imread("media/image.jpg")

# BGR to grayscale
gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.imshow("Gray", gray)

# BGR to HSV
hsv = cv.cvtColor(img, cv.COLOR_BGR2HSV)
cv.imshow("HSV", hsv)

# BGR to LAB
lab = cv.cvtColor(img, cv.COLOR_BGR2LAB)
cv.imshow("LAB", lab)

# BGR to RGB
rgb = cv.cvtColor(img, cv.COLOR_BGR2RGB)
cv.imshow("RGB", rgb)

# HSV to RGB
hsv_rgb = cv.cvtColor(hsv, cv.COLOR_HSV2RGB)
cv.imshow("HSV to RGB", hsv_rgb)

#plt.imshow(img)
#plt.show()

cv.waitKey(0)