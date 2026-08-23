import cv2 as cv
import numpy as np
img = cv.imread('Photos/Plant1.png')
hsv = cv.cvtColor(img, cv.COLOR_BGR2HSV)
lower_green = np.array([35, 50, 50])
upper_green = np.array([85,255,255])
kernel = np.ones((3,3), np.uint8)
mask = cv.inRange(hsv,lower_green,upper_green)
#eroded = cv.erode(mask,kernel)
#dilated = cv.dilate(mask,kernel)
#opening = cv.morphologyEx(
    #mask,
    #cv.MORPH_OPEN,
   # kernel
#)

#///closing = cv.morphologyEx(
   # mask,
   # cv.MORPH_CLOSE,
   # kernel
#)///

#cv.imshow("CLOSING",closing)

image = np.zeros((400,400), dtype=np.uint8)
cv.rectangle(image,(50,50),(150,150),255,-1)
cv.rectangle(image,(250,250),(350,350),255,-1)
#cv.imshow("image",image)

contours, hierarchy = cv.findContours(
    image,
    cv.RETR_EXTERNAL,
    cv.CHAIN_APPROX_SIMPLE
)

output = np.zeros((400,400), dtype=np.uint8)
cv.drawContours(
    output,
    contours,
    -1,
    255,
    2
)

#cv.imshow("contours",output)
"""
for contour in contours:
    area = cv.contourArea(contour)
    print(area)
    """


largest_contour = max(contours,key=cv.contourArea)

print(cv.contourArea(largest_contour))

cv.waitKey(0)
cv.destroyAllWindows()