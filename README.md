# 🖼️ Image Compressor

A free Python tool that compresses and resizes images for the web — smaller files mean faster websites, quicker WhatsApp/social uploads, and less storage used.

## Who it helps
Shop owners, freelancers, and website owners with heavy product photos, posters, and screenshots that slow pages down or fail to upload.

## How to use
Requires Pillow once: `pip install Pillow`

```bash
# Single image -> photo_compressed.jpg
python3 image_compressor.py photo.jpg

# Stronger compression + resize to max 1200px wide
python3 image_compressor.py photo.jpg --quality 70 --max-width 1200

# Whole folder -> optimized/ with a before/after report
python3 image_compressor.py ./photos --batch --out-dir ./optimized
```

## Features
- JPEG, PNG, and WebP support
- Quality control (1-100) and max-width resizing with high-quality Lanczos resampling
- Batch folder mode with per-file and total before/after size report
- Progressive JPEG + optimized encoding for fast web loading

---

## 🤝 Work With Me

Free tool by **Muhammad Ahtisham Irfan** — Front-End Developer & Virtual Assistant helping small businesses and agencies with clean, fast websites and reliable remote support.

- 💬 WhatsApp: https://wa.me/923079783046
- 💼 LinkedIn: https://www.linkedin.com/in/muhammad-ahtisham-irfan/
- 📧 Email: ahtishamsoftwaredeveloper@gmail.com

MIT License — free to use, share, and modify.
