import os
import urllib.request
import numpy as np
from PIL import Image, ImageFilter, ImageDraw, ImageFont

def ensure_dir(path):
    if not os.path.exists(path):
        os.makedirs(path, exist_ok=True)

def make_dirty_version(clean_img_path, output_path):
    img = Image.open(clean_img_path).convert('RGB')
    arr = np.array(img, dtype=np.float32) / 255.0

    # 1. Lift blacks and lower specular whites (dust reduces dynamic range)
    arr_dim = arr * 0.72 + 0.12

    # 2. Add warm dusty tint (desert dust: rgb(0.65, 0.58, 0.48))
    dust_tint = np.array([0.65, 0.58, 0.48], dtype=np.float32)
    arr_tinted = arr_dim * 0.68 + dust_tint * 0.32

    # 3. Add procedural micro-dust noise
    np.random.seed(42)
    noise = np.random.normal(0, 0.035, arr.shape).astype(np.float32)
    
    # 4. Add dust specks / motes
    dust_spots = (np.random.rand(*arr.shape[:2]) > 0.992).astype(np.float32)[:, :, None] * 0.15

    arr_final = np.clip(arr_tinted + noise + dust_spots, 0.0, 1.0)
    dirty_img = Image.fromarray((arr_final * 255).astype(np.uint8))

    # Subtle haze blur to simulate dusty air and smudged glass optics
    dirty_blurred = dirty_img.filter(ImageFilter.GaussianBlur(radius=0.6))
    dirty_blurred.save(output_path, 'WEBP', quality=82)
    print(f"Generated dirty version: {output_path} ({os.path.getsize(output_path)//1024} KB)")

def generate_responsive_webp(img_path, base_name, output_dir, max_size_kb=300, widths=[1600, 1200, 800, 400]):
    ensure_dir(output_dir)
    img = Image.open(img_path).convert('RGB')
    orig_w, orig_h = img.size

    for w in widths:
        if w > orig_w * 1.2:
            continue
        h = int(orig_h * (w / orig_w))
        resized = img.resize((w, h), Image.Resampling.LANCZOS)
        out_file = os.path.join(output_dir, f"{base_name}-{w}.webp")
        
        quality = 82
        resized.save(out_file, 'WEBP', quality=quality)
        while os.path.getsize(out_file) > max_size_kb * 1024 and quality > 45:
            quality -= 5
            resized.save(out_file, 'WEBP', quality=quality)
        print(f"Saved {out_file}: {w}x{h}, {os.path.getsize(out_file)//1024} KB (q={quality})")

    # Main default webp
    main_out = os.path.join(output_dir, f"{base_name}.webp")
    quality = 82
    img.save(main_out, 'WEBP', quality=quality)
    while os.path.getsize(main_out) > max_size_kb * 1024 and quality > 45:
        quality -= 5
        img.save(main_out, 'WEBP', quality=quality)
    print(f"Saved main {main_out}: {orig_w}x{orig_h}, {os.path.getsize(main_out)//1024} KB (q={quality})")

def generate_mobile_crop(clean_img_path, output_dir):
    img = Image.open(clean_img_path).convert('RGB')
    w, h = img.size
    target_ratio = 9.0 / 16.0
    crop_w = int(h * target_ratio)
    left = (w - crop_w) // 2
    crop_box = (left, 0, left + crop_w, h)
    mobile_hero = img.crop(crop_box)

    mobile_out = os.path.join(output_dir, "hero-mobile.webp")
    mobile_hero.save(mobile_out, 'WEBP', quality=84)
    print(f"Saved mobile hero: {mobile_out} ({mobile_hero.size}, {os.path.getsize(mobile_out)//1024} KB)")

    # Mobile dirty
    mobile_dirty_out = os.path.join(output_dir, "hero-mobile-dirty.webp")
    make_dirty_version_img(mobile_hero, mobile_dirty_out)

    # 600w mobile version
    mobile_600 = mobile_hero.resize((600, int(600 / target_ratio)), Image.Resampling.LANCZOS)
    mobile_600_out = os.path.join(output_dir, "hero-mobile-600.webp")
    mobile_600.save(mobile_600_out, 'WEBP', quality=80)

def make_dirty_version_img(img, output_path):
    arr = np.array(img, dtype=np.float32) / 255.0
    arr_dim = arr * 0.72 + 0.12
    dust_tint = np.array([0.65, 0.58, 0.48], dtype=np.float32)
    arr_tinted = arr_dim * 0.68 + dust_tint * 0.32
    np.random.seed(42)
    noise = np.random.normal(0, 0.035, arr.shape).astype(np.float32)
    dust_spots = (np.random.rand(*arr.shape[:2]) > 0.992).astype(np.float32)[:, :, None] * 0.15
    arr_final = np.clip(arr_tinted + noise + dust_spots, 0.0, 1.0)
    dirty_img = Image.fromarray((arr_final * 255).astype(np.uint8))
    dirty_blurred = dirty_img.filter(ImageFilter.GaussianBlur(radius=0.6))
    dirty_blurred.save(output_path, 'WEBP', quality=82)
    print(f"Saved mobile dirty: {output_path} ({os.path.getsize(output_path)//1024} KB)")

def generate_social_share(clean_img_path, output_dir):
    img = Image.open(clean_img_path).convert('RGB')
    # 1200x630 crop
    w, h = img.size
    target_ratio = 1200.0 / 630.0
    current_ratio = w / h
    if current_ratio > target_ratio:
        new_w = int(h * target_ratio)
        left = (w - new_w) // 2
        crop_box = (left, 0, left + new_w, h)
    else:
        new_h = int(w / target_ratio)
        top = (h - new_h) // 2
        crop_box = (0, top, w, top + new_h)
    social_crop = img.crop(crop_box).resize((1200, 630), Image.Resampling.LANCZOS)
    
    jpg_out = os.path.join(output_dir, "social-share.jpg")
    social_crop.save(jpg_out, 'JPEG', quality=85)
    webp_out = os.path.join(output_dir, "social-share.webp")
    social_crop.save(webp_out, 'WEBP', quality=85)
    print(f"Saved social share images: {jpg_out}, {webp_out}")

def download_and_process(urls_map, output_dir):
    ensure_dir(output_dir)
    for name, url in urls_map.items():
        temp_file = os.path.join(output_dir, f"temp_{name}.jpg")
        print(f"Downloading {name}...")
        try:
            req = urllib.request.Request(
                url, 
                headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
            )
            with urllib.request.urlopen(req) as resp, open(temp_file, 'wb') as f:
                f.write(resp.read())
            
            # Process responsive webp
            generate_responsive_webp(temp_file, name, output_dir, max_size_kb=290, widths=[1200, 800, 400])
            if os.path.exists(temp_file):
                os.remove(temp_file)
        except Exception as e:
            print(f"Error processing {name}: {e}")

def generate_stamp(output_path):
    size = 600
    img = Image.new('RGBA', (size, size), (255, 255, 255, 0))
    draw = ImageDraw.Draw(img)
    
    # Official brand blue stamp color
    blue = (0, 102, 219, 230)
    center = size // 2

    # Concentric circles
    draw.ellipse([20, 20, size-20, size-20], outline=blue, width=6)
    draw.ellipse([34, 34, size-34, size-34], outline=blue, width=2)
    draw.ellipse([90, 90, size-90, size-90], outline=blue, width=4)
    draw.ellipse([98, 98, size-98, size-98], outline=blue, width=2)

    # Center stars and text
    draw.text((center, 210), "★ ★ ★", fill=blue, anchor="mm")
    draw.text((center, 260), "BLISSFUL", fill=blue, anchor="mm")
    draw.text((center, 305), "CLEANING SERVICES", fill=blue, anchor="mm")
    draw.text((center, 345), "L.L.C", fill=blue, anchor="mm")
    draw.text((center, 385), "DUBAI - U.A.E.", fill=blue, anchor="mm")
    draw.text((center, 420), "★ ★ ★", fill=blue, anchor="mm")

    img.save(output_path, 'PNG')
    print(f"Generated official company stamp at {output_path}")

def generate_favicons(logo_path, output_dir):
    ensure_dir(output_dir)
    img = Image.open(logo_path)
    
    # Square crop the emblem / center
    w, h = img.size
    min_dim = min(w, h)
    left = (w - min_dim) // 2
    top = (h - min_dim) // 2
    square_img = img.crop((left, top, left + min_dim, top + min_dim))

    sizes = [
        ("favicon-16x16.png", (16, 16)),
        ("favicon-32x32.png", (32, 32)),
        ("apple-touch-icon.png", (180, 180)),
        ("android-chrome-192x192.png", (192, 192)),
        ("android-chrome-512x512.png", (512, 512)),
    ]

    for fname, sz in sizes:
        resized = square_img.resize(sz, Image.Resampling.LANCZOS)
        resized.save(os.path.join(output_dir, fname), 'PNG')
        print(f"Generated {fname}")

    # Generate multi-res .ico
    ico_img = square_img.resize((48, 48), Image.Resampling.LANCZOS)
    ico_img.save(os.path.join(output_dir, "favicon.ico"), format='ICO', sizes=[(16, 16), (32, 32), (48, 48)])
    print("Generated favicon.ico")

if __name__ == '__main__':
    img_dir = "assets/images"
    brand_dir = "assets/brand"
    ensure_dir(img_dir)
    ensure_dir(brand_dir)

    # 1. Living room hero & dirty version
    hero_clean = os.path.join(img_dir, "hero-living-room.png")
    generate_responsive_webp(hero_clean, "hero-living-room", img_dir, max_size_kb=480, widths=[1672, 1200, 800])
    
    dirty_out = os.path.join(img_dir, "living-room-dirty.webp")
    make_dirty_version(hero_clean, dirty_out)
    generate_responsive_webp(dirty_out, "living-room-dirty", img_dir, max_size_kb=480, widths=[1672, 1200, 800])

    # 2. Hero mobile crops
    generate_mobile_crop(hero_clean, img_dir)

    # 3. Social share
    generate_social_share(hero_clean, img_dir)

    # 4. Kitchen / Home cleaning
    kitchen_clean = os.path.join(img_dir, "kitchen-home-cleaning.png")
    generate_responsive_webp(kitchen_clean, "kitchen-home-cleaning", img_dir, max_size_kb=290, widths=[1448, 1200, 800, 400])
    generate_responsive_webp(kitchen_clean, "service-home", img_dir, max_size_kb=290, widths=[1200, 800, 400])

    # 5. Service images & textures
    services_map = {
        "service-office": "https://images.unsplash.com/photo-1497366216548-37526070297c?auto=format&fit=crop&w=1600&q=85",
        "service-move-out": "https://images.unsplash.com/photo-1600585154340-be6161a56a0c?auto=format&fit=crop&w=1600&q=85",
        "service-sofa-carpet": "https://images.unsplash.com/photo-1555041469-a586c61ea9bc?auto=format&fit=crop&w=1600&q=85",
        "service-windows": "https://images.unsplash.com/photo-1513694203232-719a280e022f?auto=format&fit=crop&w=1600&q=85",
        "service-post-construction": "https://images.unsplash.com/photo-1600210492486-724fe5c67fb0?auto=format&fit=crop&w=1600&q=85",
        "about-company": "https://images.unsplash.com/photo-1497366754035-f200968a6e72?auto=format&fit=crop&w=1600&q=85",
        "contact-bg": "https://images.unsplash.com/photo-1507652313519-d4e9174996dd?auto=format&fit=crop&w=1600&q=85",
        "texture-bubbles": "https://images.unsplash.com/photo-1518837695005-2083093ee35b?auto=format&fit=crop&w=1200&q=85",
        "texture-water-light": "https://images.unsplash.com/photo-1507525428034-b723cf961d3e?auto=format&fit=crop&w=1200&q=85"
    }
    download_and_process(services_map, img_dir)

    # 6. Stamp and favicons
    generate_stamp(os.path.join(brand_dir, "stamp.png"))
    generate_favicons(os.path.join(brand_dir, "logo.png"), brand_dir)
    # Also copy favicons to root for root /favicon.ico support
    generate_favicons(os.path.join(brand_dir, "logo.png"), ".")

    print("\n--- ALL ASSETS SUCCESSFULLY PREPARED ---")
