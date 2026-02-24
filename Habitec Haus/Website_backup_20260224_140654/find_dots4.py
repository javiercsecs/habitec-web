import sys
from PIL import Image

def find_dots(path, y, minx, maxx):
    img = Image.open(path)
    pixels = img.load()
    
    first_x = -1
    for x in range(minx, maxx):
        if pixels[x, y][3] > 10:
            first_x = x
            break
            
    print(f"{path}: first line dot starts at x={first_x}, y={y}")

find_dots('img/iso3_transparent.png', 326, 800, 1070)
