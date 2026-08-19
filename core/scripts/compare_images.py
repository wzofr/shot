import cv2
import numpy as np

def compare_images(image_1: str, image_2: str) -> bool:
    img1 = cv2.imread(image_1)
    img2 = cv2.imread(image_2)
    
    if img1 is None or img2 is None: return False
    if img1.shape != img2.shape: return False
    
    return np.array_equal(img1, img2)