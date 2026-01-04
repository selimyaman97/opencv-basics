import cv2 as cv
import numpy as np

""" img = cv.imread("media/image.jpg")
cv.imshow("Saitama", img) """

#Blank image
blank = np.zeros((500,500,3), dtype="uint8")
cv.imshow("Blank", blank)

# 1. Paint the image a certain color
blank[102:152, 102:152] = 255,255,255
cv.imshow("Green", blank)

# 2. Draw a rectangle
#cv.rectangle(blank, (0,0), (250,250), (0,255,0), thickness=2)
cv.rectangle(blank, (0,0), (blank.shape[1]//2, blank.shape[0]//2), (0,255,0), thickness=3)

# 3. Draw a circle
cv.circle(blank, (250,250), 50, (255,0,0), thickness=3)

# 4. Draw a line
cv.line(blank, (500,500), (250,250), (0,0,255), thickness=2)

# 5. Write text
cv.putText(blank, "Nostoc was here!", (25, 475), cv.FONT_HERSHEY_TRIPLEX, 1, (0,128,255))

cv.imshow("Image", blank)
cv.waitKey(0)