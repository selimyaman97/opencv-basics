import cv2 as cv

img = cv.imread("media/image.jpg")
cv.imshow("Original", img)

# Converting to graysacle
gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.imshow("Gray", gray)

# Blur
blur = cv.GaussianBlur(img, (7,7), cv.BORDER_DEFAULT)
cv.imshow("Blur", blur)

# Edge cascade
canny = cv.Canny(img, 125, 175)
cv.imshow("Canny", canny)

# Dilating the image
dilated = cv.dilate(canny, (7,7), iterations=3)
cv.imshow("Dilated", dilated)

# Eroding
eroded = cv.erode(dilated, (7,7), iterations=3)
cv.imshow("Eroded", eroded)

# Resize
resizedSmaller = cv.resize(img, None, fx=.5, fy=.5, interpolation=cv.INTER_AREA)
resizedLarger = cv.resize(img, None, fx=1.2, fy=1.2, interpolation=cv.INTER_LINEAR) # or INTER_CUBIC (higher quality but slower)
cv.imshow("Resized", resizedSmaller)

# Cropping
cropped = img[0:200, 300:500]
cv.imshow("Cropped", cropped)

cv.waitKey(0)
