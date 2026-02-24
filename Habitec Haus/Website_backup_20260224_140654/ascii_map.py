import sys
from PIL import Image

def find_line_and_text(path, start_x, start_y, w_width, w_height):
    img = Image.open(path)
    pixels = img.load()
    
    scale_y = w_height // 20
    scale_x = w_width // 40
    
    print(f"ASCII for {path} [x={start_x}..{start_x+w_width}, y={start_y}..{start_y+w_height}]")
    for y_idx in range(20):
        row_str = ""
        for x_idx in range(40):
            has_pixel = False
            
            y_base = start_y + y_idx * scale_y
            x_base = start_x + x_idx * scale_x
            
            for y_off in range(scale_y):
                for x_off in range(scale_x):
                    curr_y = y_base + y_off
                    curr_x = x_base + x_off
                    if curr_x < img.width and curr_y < img.height:
                        if pixels[curr_x, curr_y][3] > 100:
                            has_pixel = True
                            break
                if has_pixel:
                    break
            row_str += "#" if has_pixel else "."
        print(f"y={start_y + y_idx * scale_y}: " + row_str)

# The image sizes:
# iso3_transparent.png: 1772 x 1338
# Let's view the top right corner
find_line_and_text('img/iso3_transparent.png', 700, 100, 1072, 700)
print("-" * 50)
# iso4_transparent.png: 1482 x 1252
find_line_and_text('img/iso4_transparent.png', 800, 100, 682, 500)

