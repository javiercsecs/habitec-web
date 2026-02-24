import sys
from PIL import Image

def analyze_y(path, min_x):
    img = Image.open(path)
    width, height = img.size
    print(f"Image: {path} ({width}x{height}) x > {min_x}")
    pixels = img.load()
    
    # 20 bins for height
    bins = 40
    bin_width = height // bins
    counts = [0] * bins
    
    for y in range(height):
        row_count = 0
        for x in range(min_x, width):
            if pixels[x, y][3] > 100:
                row_count += 1
        b = min(y // bin_width, bins - 1)
        counts[b] += row_count

    max_count = max(counts) if max(counts) > 0 else 1
    for i, count in enumerate(counts):
        bar = '#' * int(count / max_count * 20)
        y_start = i * bin_width
        print(f"[{y_start:4d}-{y_start + bin_width:4d}] : {bar} ({count})")

analyze_y('img/iso3_transparent.png', 1300)
print("----------------")
analyze_y('img/iso4_transparent.png', 950)
