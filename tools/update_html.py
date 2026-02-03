import os

ASSETS_DIR = 'assets/images'
HTML_FILE = 'index.html'
SKIP_FILES = {'hero_bg.png'}

def update_html():
    # Identify converted files
    converted_files = []
    if os.path.exists(ASSETS_DIR):
        for filename in os.listdir(ASSETS_DIR):
            if filename.endswith('.webp'):
                original_png = filename.replace('.webp', '.png')
                if original_png not in SKIP_FILES:
                    converted_files.append(original_png)

    with open(HTML_FILE, 'r') as f:
        content = f.read()

    replacement_count = 0
    for png_file in converted_files:
        # Search for the specific path to be safe
        search_str = f"assets/images/{png_file}"
        replace_str = f"assets/images/{png_file.replace('.png', '.webp')}"

        if search_str in content:
            content = content.replace(search_str, replace_str)
            replacement_count += 1
            print(f"Updated: {search_str} -> {replace_str}")

    with open(HTML_FILE, 'w') as f:
        f.write(content)

    print(f"\nTotal references updated: {replacement_count}")

if __name__ == '__main__':
    update_html()
