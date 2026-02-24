import sys
from PIL import Image

def erase_boxes(path, out_path, boxes):
    img = Image.open(path)
    pixels = img.load()
    width, height = img.size
    
    for box in boxes:
        min_x, max_x, min_y, max_y = box
        for x in range(width):
            for y in range(height):
                if min_x <= x <= max_x and min_y <= y <= max_y:
                    r, g, b, a = pixels[x, y]
                    pixels[x, y] = (r, g, b, 0)
                    
    img.save(out_path, "PNG")
    print(f"Erased perfectly {path} -> {out_path}")

# For iso3: 
# Erase just the text box: x=1440..1772, y=250..400
erase_boxes('img/iso3_transparent.png', 'img/iso3_transparent.png', [
    (1440, 1772, 250, 400)
])

# For iso4:
# Erase just the text box: x=1140..1482, y=140..260
erase_boxes('img/iso4_transparent.png', 'img/iso4_transparent.png', [
    (1150, 1482, 140, 260)
])
