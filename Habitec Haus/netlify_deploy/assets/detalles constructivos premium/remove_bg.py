import sys
from PIL import Image

def make_transparent(input_path, output_path):
    img = Image.open(input_path).convert("RGBA")
    pixels = img.load()
    width, height = img.size
    
    for y in range(height):
        for x in range(width):
            r, g, b, a = pixels[x, y]
            # Make dark pixels transparent, with some tolerance for Jpeg/generation artifacts
            if r < 15 and g < 15 and b < 15:
                # Also do a soft alpha blend for anti-aliasing on edges?
                # Simple clear is better
                pixels[x, y] = (0, 0, 0, 0)
            elif r < 40 and g < 40 and b < 40:
                # Soft blend
                alpha = int(((r+g+b)/3.0 / 40.0) * 255)
                pixels[x, y] = (r, g, b, alpha)
                
    img.save(output_path, "PNG")

if __name__ == '__main__':
    make_transparent('panel_sip_pure_black.png', 'panel_sip_transparent.png')
