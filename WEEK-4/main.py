import cv2
import pytesseract
import numpy as np
from google.colab import files
from PIL import Image
from io import BytesIO

# Upload image
print("Upload an image containing text:")
uploaded = files.upload()

# Read uploaded image
filename = next(iter(uploaded))
image = cv2.imdecode(
    np.frombuffer(uploaded[filename], np.uint8),
    cv2.IMREAD_COLOR
)

if image is None:
    raise ValueError("Unable to read the uploaded image.")

# Step 1: Grayscale conversion
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Step 2: Gaussian Blur
blur = cv2.GaussianBlur(gray, (5, 5), 0)

# Step 3: Adaptive Thresholding
processed = cv2.adaptiveThreshold(
    blur,
    255,
    cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
    cv2.THRESH_BINARY,
    11,
    2
)

# Step 4: OCR using Tesseract
data = pytesseract.image_to_data(
    processed,
    config="--psm 6",
    output_type=pytesseract.Output.DICT
)

# Step 5: Extract text with confidence >= 80%
recognized_words = []

for i, word in enumerate(data["text"]):
    word = word.strip()

    try:
        confidence = float(data["conf"][i])
    except ValueError:
        continue

    if word and confidence >= 80:
        recognized_words.append(word)

# Step 6: Display results
print("\n========== OCR RESULT ==========")

if recognized_words:
    print("Extracted Text:")
    print(" ".join(recognized_words))
else:
    print("No text found with confidence of 80% or above.")

print("\n========== IMAGE DETAILS ==========")
print("Image Width:", image.shape[1])
print("Image Height:", image.shape[0])

# Display processed image
from google.colab.patches import cv2_imshow

print("\nProcessed Image:")
cv2_imshow(processed)
