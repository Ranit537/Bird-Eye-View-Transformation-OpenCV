import cv2
import numpy as np

circles = np.zeros((4,2))
count = 0
def mouseclick(event,x,y,flags,param):
    global count
    if event == cv2.EVENT_LBUTTONDOWN:
        circles[count] = x,y
        count = count+1
        print(circles)

path = "20252177-man-7211606_1280.jpg"
img = cv2.imread(path)

while True:
    if count == 4:

        poits1 = np.float32([circles[0],circles[1],circles[2],circles[3]])
        hight = 350
        width = 250
        points2 = np.float32([[0,0],[width,0],[0,hight],[width,hight]])
        matri = cv2.getPerspectiveTransform(poits1,points2)
        outpu = cv2.warpPerspective(img,matri,(width,hight))
        cv2.imshow("Output",outpu)



    cv2.imshow("output",img)
    cv2.setMouseCallback("output",mouseclick)
    cv2.waitKey(0)
