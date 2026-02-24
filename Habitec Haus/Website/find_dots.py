import sys
from PIL import Image

def find_stray_pixels(path, box):
    img = Image.open(path)
    pixels = img.load()
    min_x, max_x, min_y, max_y = box
    
    stray = []
    for x in range(min_x, max_x):
        for y in range(min_y, max_y):
            if pixels[x, y][3] > 0:
                stray.append((x, y, pixels[x, y][3]))
                
    if stray:
        print(f"Found {len(stray)} stray pixels in {path}")
        for p in stray[:10]:
            print(f"  Pixel at x={p[0]}, y={p[1]} alpha={p[2]}")
    else:
        print(f"No stray pixels in {path} in box {box}")

# Check around the line we erased for iso4 (x: 800-1150, y: 150-250)
find_stray_pixels('img/iso4_transparent.png', (800, 1150, 150, 250))
