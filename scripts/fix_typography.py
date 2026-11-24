import os

files = ['content/content.json', 'index.html', 'services.html', 'about.html', 'gallery.html', 'contact.html', '404.html']

replacements = [
    ("Dubai's", "Dubai’s"),
    ("what's", "what’s"),
    ("Let's", "Let’s"),
    ("aren't", "aren’t"),
    ("doesn't", "doesn’t"),
    ("didn't", "didn’t"),
    ("won't", "won’t"),
    ("can't", "can’t"),
    ("We've", "We’ve"),
    ("It's", "It’s"),
    ("What's included", "What’s included")
]

for fname in files:
    if not os.path.exists(fname):
        continue
    with open(fname, 'r', encoding='utf-8') as f:
        content = f.read()
    for old, new in replacements:
        content = content.replace(old, new)
    with open(fname, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Typographic quotes checked in {fname}")
