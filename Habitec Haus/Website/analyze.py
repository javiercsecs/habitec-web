import sys
from PIL import Image

def analyze_columns(path):
    img = Image.open(path)
    width, height = img.size
    print(f"Image: {path} ({width}x{height})")
    
    # 20 bins for width
    bins = 40
    bin_width = width // bins
    
    counts = [0] * bins
    
    pixels = img.load()
    for x in range(width):
        col_count = 0
        for y in range(height):
            # Check alpha channel
            if pixels[x, y][3] > 100:
                col_count += 1
        b = min(x // bin_width, bins - 1)
        counts[b] += col_count

    max_count = max(counts) if max(counts) > 0 else 1
    for i, count in enumerate(counts):
        bar = '#' * int(count / max_count * 20)
        x_start = i * bin_width
        print(f"[{x_start:4d}-{x_start + bin_width:4d}] : {bar} ({count})")

analyze_columns('img/iso3_transparent.png')
print("----------------")
analyze_columns('img/iso4_transparent.png')
