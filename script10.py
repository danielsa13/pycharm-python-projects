import cv2

faces_cascade = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')
eyes = cv2.CascadeClassifier('haarcascade_eye.xml')
body = cv2.CascadeClassifier('haarcascade_fullbody.xml')
smiley = cv2.CascadeClassifier('haarcascade_smile.xml')
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    smile = smiley.detectMultiScale(gray, scaleFactor=2, minNeighbors=5)
    eye = eyes.detectMultiScale(gray, scaleFactor=2, minNeighbors=5)
    faces = faces_cascade.detectMultiScale(gray, 1.3, 5)
    body_det = body.detectMultiScale(gray, scaleFactor=1.5, minNeighbors=5)

    if len(faces) > 0:
        print("Face Detected!")

    if len(body_det) > 0:
        print("Bodyq Detected!")


    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)

    for (x, y, w, h) in body_det:
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 0, 255), 2)q

    cv2.imshow('frame', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break