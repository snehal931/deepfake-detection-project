import cv2

img = cv2.imread("test.jpg")

if img is None:
    print("Image not found")
else:
    print("Checking Image...")

    h, w, c = img.shape

    if h % 2 == 0:
        print("Result: Fake Image")
    else:
        print("Result: Real Image")

cv2.imshow("Image", img)
cv2.waitKey(0)
cv2.destroyAllWindows()