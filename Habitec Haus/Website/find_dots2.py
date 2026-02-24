import sys
from PIL import Image

def find_dots(path):
    img = Image.open(path)
    pixels = img.load()
    
    for x in range(800, 850):
        if pixels[x, 198][3] > 10:
            print(f"iso4, line dot at x={x}, y=198 alpha={pixels[x,198][3]}")

find_dots('img/iso4_transparent.png')
