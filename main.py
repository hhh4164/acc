import csv_to_img
import numpy as np
import tkinter as tk
from tkinter import *
from PIL import Image, ImageEnhance
from pathlib import Path

def img_to_arr(path):
    img = Image.open(path)
    img = img.convert("L")
    arr = np.array(img)
    return arr

def enhance_img(img):
    enhancer = ImageEnhance.Contrast(img)
    enhanced = enhancer.enhance(2.0)

    arr = np.array(enhanced)
    threshold = 50 #change to a var input
    arr = np.where(arr > threshold, 255, 0)
    return Image.fromarray(arr.astype(np.uint8))

def main():
    csv_to_img.run()
    x, y = 250, 250
    master_arr = np.zeros((x,y), dtype = np.float64)

    path = Path('charImg')
    for item in path.iterdir():
        if item.is_file() and item.suffix in ['.png', '.jpeg', '.jpg']:
            master_arr += img_to_arr(item)
    master_arr /= 5000
    img = Image.fromarray(master_arr.astype(np.uint8))
    img = enhance_img(img)
    img.show()

main()