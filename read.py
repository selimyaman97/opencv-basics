import cv2 as cv

# Read image
img = cv.imread("media/image.jpg")

cv.imshow("Profile", img)

cv.waitKey(0)

# Read video
capture = cv.VideoCapture("media/video.mp4")

while True:
    isTrue, frame = capture.read()
    cv.imshow("Video", frame)

    if cv.waitKey(20) & 0xFF==ord("q"):
        break

capture.release()
cv.destroyAllWindows()