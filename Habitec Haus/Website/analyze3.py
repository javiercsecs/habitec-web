import sys
from PIL import Image

def find_text_bbox(path):
    img = Image.open(path)
    pixels = img.load()
    width, height = img.size
    
    # Text is typically the uppermost right-most dense cluster.
    # Let's find all pixels that have alpha > 100 in the top-right quadrant
    
    for y in range(height):
        for x in range(width):
            if pixels[x,y][3] > 100:
                pass

print('Done')
