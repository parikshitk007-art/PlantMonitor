import cv2 as cv
#img = cv.imread('Photos/cat2.jpeg')
#cv.imshow('cat2',img)

capture = cv.VideoCapture('Videos/Parikshit Intro.mp4')
while True:
    isTrue, frame = capture.read()
    cv.imshow('Video', frame)

    if cv.waitKey(20) & 0xFF==ord('d'):
        break
    
capture.release()
cv.destroyAllWindows()
