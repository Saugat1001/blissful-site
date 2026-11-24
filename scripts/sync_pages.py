import os
import re

files = ['services.html', 'about.html', 'gallery.html', 'contact.html', '404.html']

for fname in files:
    if not os.path.exists(fname):
        continue
    with open(fname, 'r', encoding='utf-8') as f:
        html = f.read()

    # Replace multiple CSS links with bundled styles.min.css
    html = re.sub(
        r'<link rel="stylesheet" href="css/fonts\.css">[\s\S]*?<link rel="stylesheet" href="css/rtl\.css">',
        '<link rel="stylesheet" href="css/styles.min.css">',
        html
    )

    # Replace logo.png in header with logo-96.webp
    html = html.replace(
        'src="assets/brand/logo.png" alt="Blissful Cleaning Services Logo" class="brand-logo" width="44" height="44"',
        'src="assets/brand/logo-96.webp" alt="Blissful Cleaning Services Logo" class="brand-logo" width="44" height="44"'
    )

    # Defer scripts
    html = html.replace(
        '<script src="js/vendor/lenis.min.js"></script>',
        '<script src="js/vendor/lenis.min.js" defer></script>'
    )

    with open(fname, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f"Updated {fname}")
