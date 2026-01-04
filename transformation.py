import cv2 as cv
import numpy as np

img = cv.imread("media/image.jpg")
cv.rectangle(img, (0,0), (img.shape[1] - 1, img.shape[0] - 1), (0,255,0), thickness=1)
#cv.imshow("Original", img)

# Translation
def translate (img, x, y):
    # -x --> Left
    # -y --> Up
    # x  --> Right
    # y  --> Down
    transMat = np.float32([[1, 0, x], [0, 1, y]])
    dimensions = (img.shape[1], img.shape[0])
    return cv.warpAffine(img, transMat, dimensions)

translated = translate(img, 100, -100)
cv.imshow("Translated", translated)

# Rotation
def rotate(img, angle, rotPoint=None):
    # angle  --> counterclockwise
    # -angle --> clockwise
    (height, width) = img.shape[:2]

    if rotPoint is None:
        rotPoint = (width//2, height//2)

    rotMat = cv.getRotationMatrix2D(rotPoint, angle, 1.0)
    dimensions = (width, height)

    return cv.warpAffine(img, rotMat, dimensions)

rotated = rotate(img, -45)
cv.imshow("Rotated", rotated)

# Flipping
flipped = cv.flip(img, 1) # 0 --> vertically, 1 --> horizontally, -1 --> both vertically and horizontally
cv.imshow("Flipped", flipped)

cv.waitKey(0)