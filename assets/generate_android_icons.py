from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "assets" / "icon-only.png"
RES = ROOT / "android" / "app" / "src" / "main" / "res"
if not SOURCE.exists():
    raise SystemExit(f"Missing app icon source: {SOURCE}")

image = Image.open(SOURCE).convert("RGBA")
# Ensure square artwork, center-cropped if a non-square source is ever supplied.
w, h = image.size
side = min(w, h)
left, top = (w-side)//2, (h-side)//2
image = image.crop((left, top, left+side, top+side)).resize((1024, 1024), Image.Resampling.LANCZOS)

# Legacy launcher icons for older Android versions.
for density, size in {"mdpi":48, "hdpi":72, "xhdpi":96, "xxhdpi":144, "xxxhdpi":192}.items():
    folder = RES / f"mipmap-{density}"
    folder.mkdir(parents=True, exist_ok=True)
    icon = image.resize((size, size), Image.Resampling.LANCZOS)
    icon.save(folder / "ic_launcher.png", optimize=True)
    icon.save(folder / "ic_launcher_round.png", optimize=True)

# Adaptive icon foreground: keep artwork inside Android's central safe area.
canvas = Image.new("RGBA", (1024, 1024), (0, 0, 0, 0))
fg = image.resize((720, 720), Image.Resampling.LANCZOS)
canvas.alpha_composite(fg, ((1024-720)//2, (1024-720)//2))
# Remove default Capacitor foreground vectors that can override our artwork.
for folder in ("drawable", "drawable-v24", "drawable-nodpi"):
    old = RES / folder / "ic_launcher_foreground.xml"
    if old.exists():
        old.unlink()

(RES / "drawable-nodpi").mkdir(parents=True, exist_ok=True)
canvas.save(
    RES / "drawable-nodpi" / "ic_launcher_foreground.png",
    optimize=True
)
(RES / "values").mkdir(parents=True, exist_ok=True)
(RES / "values" / "ic_launcher_background.xml").write_text('''<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <color name="ic_launcher_background">#D65B27</color>\n</resources>\n''', encoding="utf-8")
(RES / "mipmap-anydpi-v26").mkdir(parents=True, exist_ok=True)
adaptive = '''<?xml version="1.0" encoding="utf-8"?>\n<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">\n    <background android:drawable="@color/ic_launcher_background" />\n    <foreground android:drawable="@drawable/ic_launcher_foreground" />\n</adaptive-icon>\n'''
for name in ("ic_launcher.xml", "ic_launcher_round.xml"):
    (RES / "mipmap-anydpi-v26" / name).write_text(adaptive, encoding="utf-8")
print("Generated legacy and adaptive Kapé ni Lola launcher icons.")
