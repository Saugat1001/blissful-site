import re

pages = [
    ('index.html', 'ar/index.html'),
    ('services.html', 'ar/services.html'),
    ('about.html', 'ar/about.html'),
    ('gallery.html', 'ar/gallery.html'),
    ('contact.html', 'ar/contact.html'),
]

for en_file, ar_file in pages:
    with open(en_file, 'r', encoding='utf-8') as f:
        content = f.read()

    # Add hreflang links if missing
    hreflang_tags = f'''  <link rel="alternate" hreflang="en" href="https://blissfulcleaning.ae/{en_file}">
  <link rel="alternate" hreflang="ar" href="https://blissfulcleaning.ae/{ar_file}">
  <link rel="alternate" hreflang="x-default" href="https://blissfulcleaning.ae/{en_file}">'''
    
    if 'hreflang="ar"' not in content:
        content = content.replace(f'<link rel="canonical" href="https://blissfulcleaning.ae/{en_file}">',
                                  f'<link rel="canonical" href="https://blissfulcleaning.ae/{en_file}">\n{hreflang_tags}')

    # Update header desktop lang switch to anchor link
    old_desktop_btn = r'<button type="button" class="lang-switch" data-action="toggle-lang" aria-label="Switch Language to Arabic">\s*<span>عربي</span>\s*</button>'
    new_desktop_link = f'<a href="{ar_file}" class="lang-switch" aria-label="عرض الموقع باللغة العربية"><span>عربي</span></a>'
    content = re.sub(old_desktop_btn, new_desktop_link, content)

    # Update mobile lang switch to anchor link
    old_mobile_btn = r'<button type="button" class="lang-switch" data-action="toggle-lang"[^>]*>\s*<span>[^<]*</span>\s*</button>'
    new_mobile_link = f'<a href="{ar_file}" class="lang-switch" style="align-self: flex-start; margin-top: var(--space-md);" aria-label="عرض الموقع باللغة العربية"><span>تغيير إلى العربية (AR)</span></a>'
    content = re.sub(old_mobile_btn, new_mobile_link, content)

    with open(en_file, 'w', encoding='utf-8') as f:
        f.write(content)

    print(f"Updated hreflang and lang switch in {en_file}")
