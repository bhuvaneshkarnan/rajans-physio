import os
from PIL import Image, ImageOps

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
SRC_DIR = os.path.join(ROOT_DIR, 'Doctors')
DEST_DIR = os.path.join(ROOT_DIR, 'assets', 'images')


def save_doctor_jpeg(src_name, dest_name, max_dim=1254, quality=90, crop_ratio=None, focus_x=0.5):
    src_path = os.path.join(SRC_DIR, src_name)
    if not os.path.exists(src_path):
        raise FileNotFoundError(f"Missing doctor image: {src_path}")

    im = Image.open(src_path)
    im = ImageOps.exif_transpose(im)
    if im.mode in ('RGBA', 'LA', 'P'):
        bg = Image.new('RGB', im.size, (250, 246, 238))
        if im.mode == 'P':
            im = im.convert('RGBA')
        bg.paste(im, (0, 0), im.split()[-1] if 'A' in im.getbands() else None)
        im = bg
    elif im.mode != 'RGB':
        im = im.convert('RGB')

    w, h = im.size
    if crop_ratio is not None:
        current_ratio = w / float(h)
        if current_ratio > crop_ratio:
            new_w = int(round(h * crop_ratio))
            center_x = int(round(w * focus_x))
            left = max(0, min(w - new_w, center_x - new_w // 2))
            im = im.crop((left, 0, left + new_w, h))
            w, h = im.size

    if max(w, h) > max_dim:
        scale = max_dim / float(max(w, h))
        im = im.resize((int(w * scale), int(h * scale)), Image.Resampling.LANCZOS)

    dest_path = os.path.join(DEST_DIR, dest_name)
    im.save(dest_path, 'JPEG', quality=quality, optimize=True, progressive=True)
    print(f"[OK] {src_name:28s} -> {dest_name:30s} | {im.size[0]}x{im.size[1]} | {os.path.getsize(dest_path)/1024:.1f} KB")
    return im


def run():
    os.makedirs(DEST_DIR, exist_ok=True)
    doctor_map = [
        ('Dr Prabhu Rajan,PT.jpeg', 'dr_prabhu_rajan_profile.jpg', None, 0.5),
        ('Ms. Arya. G.jpg', 'ms_arya_g.jpg', None, 0.5),
        ('Dr. BHAVANI.G ,PT.jpeg', 'dr_bhavani_g.jpg', None, 0.5),
        ('Dr. Rasica. R, PT.jpeg', 'dr_rasica_r.jpg', None, 0.5),
        ('SP. Vijaykumar.jpg', 'sp_vijaykumar.jpg', 1214 / 1295, 0.52),
    ]

    for src, dest, crop_ratio, focus_x in doctor_map:
        im = save_doctor_jpeg(src, dest, max_dim=1254, quality=90, crop_ratio=crop_ratio, focus_x=focus_x)
        if dest == 'dr_prabhu_rajan_profile.jpg':
            w, h = im.size
            crop_box = (int(w * 0.18), int(h * 0.01), int(w * 0.72), int(h * 0.55))
            avatar = im.crop(crop_box).resize((160, 160), Image.Resampling.LANCZOS)
            avatar.save(os.path.join(DEST_DIR, 'dr_prabhu_rajan_avatar.jpg'), 'JPEG', quality=90, optimize=True)
            print("[OK] Refreshed dr_prabhu_rajan_avatar.jpg (160x160)")


if __name__ == '__main__':
    run()
