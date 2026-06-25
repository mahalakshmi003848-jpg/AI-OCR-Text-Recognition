import os
import cv2
import pytesseract

# Path to Tesseract executable
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Correct tessdata folder
os.environ["TESSDATA_PREFIX"] = r"C:\Program Files\Tesseract-OCR\tessdata"

# Read image
image = cv2.imread("sample.png")

if image is None:
    print("Error: sample.png not found!")
    exit()

gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

text = pytesseract.image_to_string(gray, lang="eng")

print("Detected Text:\n")
print(text)

cv2.imwrite("output.png", image)

print("OCR completed successfully!")