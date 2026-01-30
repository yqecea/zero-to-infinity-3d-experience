## 2026-01-30 - Hero Background Dependency
**Learning:** The hero section's WebGL shader (UnicornStudio) relies on `assets/images/hero_bg.png` specifically. It does not use the updated WebP format and replacing it or deleting the PNG breaks the shader initialization or fallback.
**Action:** When optimizing assets, always exclude `hero_bg.png` from format conversion or deletion unless the shader configuration is also updated.
