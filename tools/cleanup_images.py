import os

ASSETS_DIR = 'assets/images'
SKIP_FILES = {'hero_bg.png'}

def cleanup():
    count = 0
    if os.path.exists(ASSETS_DIR):
        for filename in os.listdir(ASSETS_DIR):
            if filename.endswith('.png'):
                if filename in SKIP_FILES:
                    print(f"Skipping {filename}")
                    continue

                # Check if webp exists
                webp_file = filename.replace('.png', '.webp')
                if os.path.exists(os.path.join(ASSETS_DIR, webp_file)):
                    os.remove(os.path.join(ASSETS_DIR, filename))
                    print(f"Deleted {filename}")
                    count += 1
                else:
                    print(f"Warning: {filename} has no WebP counterpart. Keeping it.")

    print(f"\nDeleted {count} PNG files.")

if __name__ == '__main__':
    cleanup()
