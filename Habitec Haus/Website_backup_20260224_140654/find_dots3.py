import sys
from PIL import Image

def find_dots(path):
    img = Image.open(path)
    pixels = img.load()
    
    first_x = -1
    for x in range(600, 900):
        if pixels[x, 198][3] > 10:
            first_x = x
            break
            
    print(f"iso4, line dot starts at x={first_x}, y=198")

find_dots('img/iso4_transparent.png')
