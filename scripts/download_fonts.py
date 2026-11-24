import os
import re
import urllib.request

fonts_dir = "assets/fonts"
css_file = "css/fonts.css"
os.makedirs(fonts_dir, exist_ok=True)
os.makedirs("css", exist_ok=True)

url = "https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Outfit:wght@400;600;700;800&family=IBM+Plex+Sans+Arabic:wght@400;600;700&display=swap"
req = urllib.request.Request(
    url,
    headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'}
)

with urllib.request.urlopen(req) as resp:
    css_content = resp.read().decode('utf-8')

# Find all url(https://...)
pattern = re.compile(r'url\((https://[^)]+)\)')
matches = pattern.findall(css_content)

downloaded_map = {}
for i, font_url in enumerate(set(matches)):
    # Create clean local filename
    ext = font_url.split('.')[-1]
    # parse font family from context or hash
    filename = f"font-{i:02d}.{ext}"
    local_path = os.path.join(fonts_dir, filename)
    
    print(f"Downloading {font_url} -> {local_path}...")
    f_req = urllib.request.Request(font_url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(f_req) as f_resp, open(local_path, 'wb') as f_out:
        f_out.write(f_resp.read())
    downloaded_map[font_url] = f"../assets/fonts/{filename}"

# Replace URLs in CSS
local_css = css_content
for remote_url, local_url in downloaded_map.items():
    local_css = local_css.replace(remote_url, local_url)

with open(css_file, 'w', encoding='utf-8') as f:
    f.write(local_css)

print(f"Successfully generated self-hosted fonts CSS: {css_file} with {len(downloaded_map)} files.")
