## 2024-05-22 - [Optimizing Image Assets]
**Learning:** The project was using unoptimized PNG images for backgrounds and diagrams, which significantly increases load time. Converting these to WebP format reduces file size without noticeable quality loss.
**Action:** Always check `assets/images` for opportunities to use modern formats like WebP or AVIF. Ensure fallbacks or critical assets (like `hero_bg.png` for shaders) are preserved.
