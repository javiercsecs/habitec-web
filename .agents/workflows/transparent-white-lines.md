---
description: Convert a black and white drawing into a transparent white line drawing image
---
# Convert Black and White drawing into transparent white lines

This workflow is useful when the user provides an image with a dark or light background containing a planimetry, drawing, or sketch, and they want it to perfectly blend into a dark website background as pure white lines, without any background boxes or artifacts.

**Note:** Relying strictly on CSS filters (`invert`, `mix-blend-mode`) often leaves artifacts (such as dark gray boxes instead of pure black/transparent) due to display color profiles or anti-aliasing. The best approach is to process the image with Python.

### Steps:

1. Create a Python script (e.g., `process_img.py`) in the project to convert the image.
   ```python
   import sys
   from PIL import Image

   def convert_to_white_lines(input_path, output_path):
       try:
           # Open as grayscale to handle any color profile issues
           img = Image.open(input_path).convert('L')
           # Create a new image with same size, RGBA mode for transparency
           out = Image.new('RGBA', img.size)
           
           # Get grayscale pixel data
           img_data = img.getdata()
           out_data = []
           
           for v in img_data:
               # v is grayscale value: 0 is pure black, 255 is pure white
               # We want white lines (R=255, G=255, B=255)
               # We want white background of the original to be fully transparent (A=0)
               # We want black lines of the original to be fully opaque white (A=255)
               # The alpha channel is directly inversely proportional to brightness: 255 - v
               a = 255 - v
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
   ```

2. Run the script for the user's images using the `run_command` tool. Ensure PIL is installed first (`pip install Pillow` or `python3 -c "import PIL"` check).
   ```bash
   python3 process_img.py input_image.png output_transparent_lines.png
   ```

3. Update the HTML/CSS code to use the newly generated native transparent images. Make sure to remove any hacky `mix-blend-mode: screen` or `filter: invert(1)` CSS applied previously, as they are no longer necessary and can cause artifacts.
