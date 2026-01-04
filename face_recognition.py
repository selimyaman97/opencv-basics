import os
import cv2 as cv
import numpy as np

haar_cascade = cv.CascadeClassifier("haar_face.xml")

face_recognizer = cv.face.LBPHFaceRecognizer_create()
face_recognizer.read("face_trained.yml")

people = []
for i in os.listdir(r"D:\OpenCV\media\faces\train"):
    people.append(i)

img = cv.imread(r"D:\OpenCV\media\faces\val\mindy_kaling\1.jpg")

gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)

# Detect the face in the image
faces_rect = haar_cascade.detectMultiScale(gray, 1.1, 4)

for (x, y, w, h) in faces_rect:
    faces_roi = gray[y:y+h, x:x+w]

    label, confidence = face_recognizer.predict(faces_roi)
    print(f"Label: {people[label]} with confidence of {confidence}")

    cv.putText(img, str(people[label]), (20, 30), cv.FONT_HERSHEY_COMPLEX, 1.0, (0, 255, 0), thickness=2)
    cv.rectangle(img, (x,y), (x+w, y+h), (0, 255, 0), thickness=2)

cv.imshow("Detected Face", img)

cv.waitKey(0)