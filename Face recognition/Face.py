import cv2
import face_recognition

# Read the image
image = cv2.imread("Albert Einstein.jpg")
# Convert the image to a numpy array
rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
image_encoding = face_recognition.face_encodings(rgb_image)

# Display
cv2.imshow("Image", image)
cv2.waitKey(0)

