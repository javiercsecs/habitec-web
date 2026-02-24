import sys
from PIL import Image

def convert_to_white_lines(input_path, output_path):
    try:
        # Open as RGBA to convert any potential issues, then convert to grayscale
        img = Image.open(input_path).convert('L')
        # Create a new image with same size, RGBA mode
        out = Image.new('RGBA', img.size)
        
        # Get data
        img_data = img.getdata()
        out_data = []
        
        for v in img_data:
            # v is grayscale value: 0 is black, 255 is white
            # We want white lines (R=255, G=255, B=255)
            # We want white background to be transparent (A=0)
            # We want black lines to be opaque (A=255)
            # So alpha is 255 - v
            a = 255 - v
            # To increase the opacity slightly for light grays (optional, if lines are thin)
            # We can optionally scale or just use a=255-v
            out_data.append((255, 255, 255, a))
            
        out.putdata(out_data)
        out.save(output_path, "PNG")
        print(f"Successfully processed {input_path} -> {output_path}")
    except Exception as e:
        print(f"Error processing {input_path}: {e}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: process_img.py <input> <output>")
        sys.exit(1)
    convert_to_white_lines(sys.argv[1], sys.argv[2])
