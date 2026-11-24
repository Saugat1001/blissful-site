import re
import os

css_files = [
    'css/fonts.css',
    'css/variables.css',
    'css/base.css',
    'css/components.css',
    'css/pages.css',
    'css/rtl.css'
]

combined = []
for f in css_files:
    if os.path.exists(f):
        with open(f, 'r', encoding='utf-8') as handle:
            combined.append(f"/* === {f} === */\n" + handle.read())

bundle_content = "\n\n".join(combined)

with open('css/styles.css', 'w', encoding='utf-8') as out:
    out.write(bundle_content)

# Simple clean minifier
minified = re.sub(r'/\*.*?\*/', '', bundle_content, flags=re.DOTALL)
minified = re.sub(r'\s+', ' ', minified)
minified = re.sub(r'\s*([{:;,>+])\s*', r'\1', minified)
minified = minified.replace(';}', '}')

with open('css/styles.min.css', 'w', encoding='utf-8') as out_min:
    out_min.write(minified.strip())

print(f"Bundled CSS: css/styles.css ({os.path.getsize('css/styles.css')} bytes)")
print(f"Minified CSS: css/styles.min.css ({os.path.getsize('css/styles.min.css')} bytes)")
