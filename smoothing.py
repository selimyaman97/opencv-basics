import cv2 as cv

img = cv.imread("media/image.jpg")
cv.imshow("Original", img)

# Averaging
average = cv.blur(img, (3,3))
cv.imshow("Average", average)

# Gaussian blur
gauss = cv.GaussianBlur(img, (3,3), 0)
cv.imshow("Gaussian", gauss)

# Median blur
median = cv.medianBlur(img, 3)
cv.imshow("Median", median)

# Bilateral
bilateral = cv.bilateralFilter(img, 10, 35, 35)
cv.imshow("Bilateral", bilateral)

cv.waitKey(0)