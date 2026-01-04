import cv2 as cv

haar_cascade = cv.CascadeClassifier("haar_face.xml")

# Single face
img = cv.imread("media/lady.jpg")
gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)

faces_rect = haar_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=3)

print(f"Number of faces found = {len(faces_rect)}")

for (x, y, w, h) in faces_rect:
    cv.rectangle(img, (x,y), (x+w, y+h), (0, 255, 0), thickness=2)

cv.imshow("Face", img)

# Multiple faces 1
group1 = cv.imread("media/group_1.jpg")
group1_gray = cv.cvtColor(group1, cv.COLOR_BGR2GRAY)

group1_faces_rect = haar_cascade.detectMultiScale(group1_gray, scaleFactor=1.1, minNeighbors=6)

print(f"Number of faces found in group 1 = {len(group1_faces_rect)}")

for (x, y, w, h) in group1_faces_rect:
    cv.rectangle(group1, (x,y), (x+w, y+h), (0, 255, 0), thickness=2)

cv.imshow("Faces of group 1", group1)

# Multiple faces 2
group2 = cv.imread("media/group_2.jpg")
group2_gray = cv.cvtColor(group2, cv.COLOR_BGR2GRAY)

group2_faces_rect = haar_cascade.detectMultiScale(group2_gray, scaleFactor=1.1, minNeighbors=1)

print(f"Number of faces found in group 2 = {len(group2_faces_rect)}")

for (x, y, w, h) in group2_faces_rect:
    cv.rectangle(group2, (x,y), (x+w, y+h), (0, 255, 0), thickness=2)

cv.imshow("Faces of group 2", group2)

cv.waitKey(0)