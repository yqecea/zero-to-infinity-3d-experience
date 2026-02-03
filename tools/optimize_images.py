import os
from PIL import Image

ASSETS_DIR = 'assets/images'
SKIP_FILES = {'hero_bg.png'}

def optimize_images():
    if not os.path.exists(ASSETS_DIR):
        print(f"Directory {ASSETS_DIR} not found.")
        return

    count = 0
    saved_size = 0

    for filename in os.listdir(ASSETS_DIR):
        if filename.lower().endswith('.png') and filename not in SKIP_FILES:
            filepath = os.path.join(ASSETS_DIR, filename)
            try:
                with Image.open(filepath) as img:
                    webp_filename = os.path.splitext(filename)[0] + '.webp'
                    webp_filepath = os.path.join(ASSETS_DIR, webp_filename)

                    # Convert to WebP
                    img.save(webp_filepath, 'WEBP', quality=80)

                    original_size = os.path.getsize(filepath)
                    new_size = os.path.getsize(webp_filepath)
                    saved_size += (original_size - new_size)

                    print(f"Converted {filename} ({original_size/1024:.1f}KB) -> {webp_filename} ({new_size/1024:.1f}KB)")
                    count += 1
            except Exception as e:
                print(f"Failed to convert {filename}: {e}")

    print(f"\nTotal images converted: {count}")
    print(f"Total size saved: {saved_size/1024:.1f}KB")

if __name__ == '__main__':
    optimize_images()
