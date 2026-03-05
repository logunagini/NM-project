import cv2
import numpy as np
from PIL import Image

def preprocess_image(image: Image.Image) -> Image.Image:
    """
    Preprocess the uploaded image using OpenCV.
    - Resize to standard size (640x480)
    - Adjust brightness and contrast
    - Improve clarity (simple sharpening)

    Args:
        image (PIL.Image): The uploaded image

    Returns:
        PIL.Image: The processed image
    """
    # Convert PIL to numpy array
    img_array = np.array(image)

    # Convert RGB to BGR for OpenCV
    img_bgr = cv2.cvtColor(img_array, cv2.COLOR_RGB2BGR)

    # Resize to standard size
    img_resized = cv2.resize(img_bgr, (640, 480))

    # Adjust brightness and contrast
    # alpha > 1 increases contrast, beta increases brightness
    img_adjusted = cv2.convertScaleAbs(img_resized, alpha=1.2, beta=10)

    # Improve clarity: simple sharpening
    kernel = np.array([[-1,-1,-1], [-1,9,-1], [-1,-1,-1]])
    img_sharp = cv2.filter2D(img_adjusted, -1, kernel)

    # Convert back to RGB
    img_rgb = cv2.cvtColor(img_sharp, cv2.COLOR_BGR2RGB)

    # Convert back to PIL Image
    processed_image = Image.fromarray(img_rgb)

    return processed_image