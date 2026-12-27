import os
import numpy as np
from PIL import Image, ImageDraw

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
SRC_LOGO = os.path.join(ROOT_DIR, 'clinic logo.jpg')
ASSETS_IMG = os.path.join(ROOT_DIR, 'assets', 'images')

os.makedirs(ASSETS_IMG, exist_ok=True)

im = Image.open(SRC_LOGO).convert('RGB')
arr = np.array(im)

# Detect pink (#ED1D7F-ish) and navy (#233E85-ish) emblem pixels (ignore white background & black text)
r, g, b = arr[:, :, 0].astype(int), arr[:, :, 1].astype(int), arr[:, :, 2].astype(int)
is_pink = (r > 150) & (b > 70) & (g < 120) & ((r - g) > 80)
is_navy = (b > 80) & (r < 90) & (g < 100) & ((b - r) > 35)
emblem_mask = is_pink | is_navy

ys, xs = np.where(emblem_mask)
min_x, max_x = int(xs.min()), int(xs.max())
min_y, max_y = int(ys.min()), int(ys.max())
print(f"Detected emblem bounds in {im.size}: x=({min_x}, {max_x}), y=({min_y}, {max_y}), w={max_x-min_x+1}, h={max_y-min_y+1}")

# Compute clean square centered on the circle
cx = (min_x + max_x) / 2.0
cy = (min_y + max_y) / 2.0
radius = max((max_x - min_x + 1), (max_y - min_y + 1)) / 2.0

# Create high-resolution circular emblem on pure white disc with subtle margin for crisp anti-aliasing
canvas_size = 1024
inner_pad_ratio = 0.04  # crisp white ring around emblem so it pops in dark browser tabs too
draw_radius = (canvas_size / 2.0) * (1.0 - inner_pad_ratio)

# Crop emblem area slightly beyond detected circle
crop_r = radius / (1.0 - inner_pad_ratio)
left = cx - crop_r
top = cy - crop_r
right = cx + crop_r
bottom = cy + crop_r

# Paste onto white canvas safely handling out-of-bounds crop
master_sq = Image.new('RGB', (int(round(crop_r * 2)), int(round(crop_r * 2))), (255, 255, 255))
src_l = max(0, int(round(left)))
src_t = max(0, int(round(top)))
src_r = min(im.width, int(round(right)))
src_b = min(im.height, int(round(bottom)))
dst_l = int(round(src_l - left))
dst_t = int(round(src_t - top))
master_sq.paste(im.crop((src_l, src_t, src_r, src_b)), (dst_l, dst_t))
master_sq = master_sq.resize((canvas_size, canvas_size), Image.Resampling.LANCZOS)

# Mask out the black outer ring text by keeping only the inner emblem circle (slightly smaller than outer edge)
# Supersample circle mask 4x for ultra-clean anti-aliased edge
ss = 4
mask_emblem = Image.new('L', (canvas_size * ss, canvas_size * ss), 0)
mdraw = ImageDraw.Draw(mask_emblem)
e_pad = (canvas_size / 2.0) * 0.075  # trim tight against pink/navy circle edge to drop stray black text
# First mask emblem itself (pink/navy/white spine inside radius) onto solid white disc
mdraw.ellipse(
    [e_pad * ss, e_pad * ss, (canvas_size - e_pad) * ss, (canvas_size - e_pad) * ss],
    fill=255
)
# Wait: calculate exact emblem radius in canvas coordinates:
# radius mapped to canvas_size * (1 - inner_pad_ratio) / 2
emblem_r_canvas = (canvas_size / 2.0) * (1.0 - inner_pad_ratio) * 0.992
c_half = canvas_size / 2.0
mask_inner = Image.new('L', (canvas_size * ss, canvas_size * ss), 0)
idraw = ImageDraw.Draw(mask_inner)
idraw.ellipse(
    [(c_half - emblem_r_canvas) * ss, (c_half - emblem_r_canvas) * ss,
     (c_half + emblem_r_canvas) * ss, (c_half + emblem_r_canvas) * ss],
    fill=255
)
mask_inner = mask_inner.resize((canvas_size, canvas_size), Image.Resampling.LANCZOS)

# White outer circle badge (transparent outside so it looks crisp on both light and dark browser tabs)
white_bg = Image.new('RGBA', (canvas_size, canvas_size), (255, 255, 255, 255))
emblem_rgba = master_sq.convert('RGBA')
# Replace corners of inner circle with pure white (removes any black letters touching outside the circle!)
inner_clean = Image.composite(emblem_rgba, white_bg, mask_inner)

# Also force near-black outer text pixels close to the rim (distance > 0.90*r) to white just in case
ic_arr = np.array(inner_clean)
yy, xx = np.ogrid[:canvas_size, :canvas_size]
dist = np.sqrt((xx - c_half + 0.5) ** 2 + (yy - c_half + 0.5) ** 2)
dark_rim = (dist > emblem_r_canvas * 0.88) & (ic_arr[:, :, 0] < 90) & (ic_arr[:, :, 1] < 90) & (ic_arr[:, :, 2] < 90)
ic_arr[dark_rim] = [255, 255, 255, 255]
inner_clean = Image.fromarray(ic_arr, 'RGBA')

# Outer circular alpha mask (full 1024 white disc containing emblem)
mask_outer = Image.new('L', (canvas_size * ss, canvas_size * ss), 0)
odraw = ImageDraw.Draw(mask_outer)
odraw.ellipse([0, 0, canvas_size * ss - 1, canvas_size * ss - 1], fill=255)
mask_outer = mask_outer.resize((canvas_size, canvas_size), Image.Resampling.LANCZOS)

badge_rgba = Image.new('RGBA', (canvas_size, canvas_size), (0, 0, 0, 0))
badge_rgba.paste(inner_clean, (0, 0), mask_outer)

# Save circular transparent favicons
def save_png(img, rel_path, size):
    out = os.path.join(ROOT_DIR, rel_path)
    resized = img.resize((size, size), Image.Resampling.LANCZOS)
    resized.save(out, 'PNG', optimize=True)
    print(f"[OK] {rel_path:36s} | {size}x{size} | {os.path.getsize(out):,} bytes")

save_png(badge_rgba, 'favicon-16x16.png', 16)
save_png(badge_rgba, 'favicon-32x32.png', 32)
save_png(badge_rgba, 'favicon-48x48.png', 48)
save_png(badge_rgba, 'favicon-192x192.png', 192)
save_png(badge_rgba, 'favicon-512x512.png', 512)
save_png(badge_rgba, 'assets/images/clinic_favicon.png', 192)

# Apple Touch Icon (180x180 opaque white square with safe padding per iOS guidelines)
apple_canvas = Image.new('RGB', (canvas_size, canvas_size), (255, 255, 255))
apple_emblem = badge_rgba.resize((int(canvas_size * 0.86), int(canvas_size * 0.86)), Image.Resampling.LANCZOS)
offset = (canvas_size - apple_emblem.width) // 2
apple_canvas.paste(apple_emblem, (offset, offset), apple_emblem)
apple_180 = apple_canvas.resize((180, 180), Image.Resampling.LANCZOS)
apple_out = os.path.join(ROOT_DIR, 'apple-touch-icon.png')
apple_180.save(apple_out, 'PNG', optimize=True)
print(f"[OK] {'apple-touch-icon.png':36s} | 180x180 | {os.path.getsize(apple_out):,} bytes")

# Multi-size root favicon.ico (16, 32, 48)
ico_out = os.path.join(ROOT_DIR, 'favicon.ico')
badge_rgba.save(ico_out, format='ICO', sizes=[(16, 16), (32, 32), (48, 48)])
print(f"[OK] {'favicon.ico':36s} | 16/32/48 | {os.path.getsize(ico_out):,} bytes")
