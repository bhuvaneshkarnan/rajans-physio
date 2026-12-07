import io
import os
import re
from PIL import Image, ImageOps

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
SRC_DIR = os.path.join(ROOT_DIR, 'Clinic-Photo')
DEST_DIR = os.path.join(ROOT_DIR, 'assets', 'images')


def extract_arw_jpeg(arw_path):
    """Extract the highest-resolution embedded JPEG preview from a Sony .ARW file."""
    with open(arw_path, 'rb') as f:
        data = f.read()

    pos = 0
    best = None
    while True:
        start = data.find(b'\xff\xd8\xff', pos)
        if start == -1:
            break
        search_pos = start + 3
        while True:
            end = data.find(b'\xff\xd9', search_pos)
            if end == -1:
                break
            chunk = data[start:end + 2]
            try:
                im = Image.open(io.BytesIO(chunk))
                im.load()
                area = im.size[0] * im.size[1]
                if best is None or area > best[0]:
                    best = (area, chunk)
                break
            except Exception:
                search_pos = end + 2
        pos = start + 3

    if not best:
        raise RuntimeError(f"Could not extract embedded JPEG from {arw_path}")
    return Image.open(io.BytesIO(best[1]))


def save_optimized_jpeg(im, dest_path, max_dim=1600, quality=90):
    """Flatten RGBA onto clean neutral cream/white if needed, resize if oversized, and save progressive JPEG."""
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
    if max(w, h) > max_dim:
        scale = max_dim / float(max(w, h))
        im = im.resize((int(w * scale), int(h * scale)), Image.Resampling.LANCZOS)

    im.save(dest_path, 'JPEG', quality=quality, optimize=True, progressive=True)
    return im.size, os.path.getsize(dest_path)


def run():
    os.makedirs(DEST_DIR, exist_ok=True)

    # Mapping of Clinic-Photo source filename -> (dest filename, rotation degrees CCW, max_dim)
    photo_map = [
        ('Dr. Prabhu Rajan.png', 'dr_prabhu_rajan_profile.jpg', 0, 1254),
        ('Front view.jpg', 'clinic_front_view.jpg', 0, 1400),
        ('Front Office.ARW', 'clinic_front_office.jpg', 90, 1400),  # Raw shot is rotated sideways; +90 CCW fixes upright
        ('waiting area.ARW', 'clinic_waiting_area.jpg', 0, 1500),
        ('Machine.png', 'clinic_laser_machines.jpg', 0, 1500),
        ('Electro room.jpg', 'clinic_electro_room.jpg', 0, 1500),
        ('Manipulation room.jpg', 'clinic_manipulation_room.jpg', 0, 1500),
        ('Manipulation bed.jpg', 'clinic_manipulation_bed.jpg', 0, 1500),
        ('Shockwave.jpg', 'clinic_shockwave_unit.jpg', 0, 1400),
        ('Tecar.jpg', 'clinic_tecar_unit.jpg', 0, 1400),
        ('Rehab area 4.jpg', 'clinic_rehab_studio.jpg', 0, 1500),
        ('Rehab area 3.jpg', 'clinic_rehab_archway.jpg', 0, 1500),
        ('Reahab area 3.jpg', 'clinic_rehab_lounge.jpg', 0, 1500),
        ('Rehab area 1.jpg', 'clinic_rehab_cycle.jpg', 0, 1400),
        ('Speech room.png', 'clinic_speech_room_1.jpg', 0, 1500),
        ('Speech 2.jpg', 'clinic_speech_room_2.jpg', 0, 1500),
        ('Side board 1.jpg', 'clinic_side_board_services.jpg', 0, 1282),
        ('Side board 2.jpg', 'clinic_side_board_conditions.jpg', 0, 1400),
    ]

    for src_name, dest_name, rot, max_dim in photo_map:
        src_path = os.path.join(SRC_DIR, src_name)
        dest_path = os.path.join(DEST_DIR, dest_name)
        if not os.path.exists(src_path):
            raise FileNotFoundError(f"Missing source photo: {src_path}")

        if src_name.lower().endswith('.arw'):
            im = extract_arw_jpeg(src_path)
        else:
            im = Image.open(src_path)

        im = ImageOps.exif_transpose(im)
        if rot:
            im = im.rotate(rot, expand=True)

        size, nbytes = save_optimized_jpeg(im, dest_path, max_dim=max_dim, quality=90)
        print(f"[OK] {src_name:24s} -> {dest_name:34s} | {size[0]}x{size[1]} | {nbytes/1024:6.1f} KB")

    # Also update dr_prabhu_rajan_avatar.jpg cleanly from Dr. Prabhu Rajan.png
    avatar_src = Image.open(os.path.join(SRC_DIR, 'Dr. Prabhu Rajan.png')).convert('RGB')
    w, h = avatar_src.size
    # Crop centered on his head & upper torso cleanly
    crop_box = (int(w * 0.18), int(h * 0.01), int(w * 0.72), int(h * 0.55))
    avatar = avatar_src.crop(crop_box).resize((160, 160), Image.Resampling.LANCZOS)
    avatar_path = os.path.join(DEST_DIR, 'dr_prabhu_rajan_avatar.jpg')
    avatar.save(avatar_path, 'JPEG', quality=90, optimize=True)
    print(f"[OK] Updated dr_prabhu_rajan_avatar.jpg (160x160)")

    # Remove old Practo-watermarked clinic photos & unused Webflow stock JPEGs
    old_to_remove = [
        'clinic_entrance.jpg',
        'clinic_interior_reception.jpg',
        'clinic_treatment_beds.jpg',
        'clinic_therapy_equipment.jpg',
        'clinic_consultation_area.jpg',
        'clinic_treatment_room_1.jpg',
        'clinic_photo_banner_1.jpg',
        'clinic_photo_banner_2.jpg',
        'clinic_exterior_board.jpg',
    ]
    # Also remove legacy Webflow stock raster images (keep logos, favicon, og cards, and decorative SVGs)
    for fname in os.listdir(DEST_DIR):
        if (fname.startswith('6450') or fname.startswith('6475')) and fname.lower().endswith(('.jpg', '.jpeg', '.png')):
            old_to_remove.append(fname)

    removed_count = 0
    for fname in sorted(set(old_to_remove)):
        p = os.path.join(DEST_DIR, fname)
        if os.path.exists(p):
            os.remove(p)
            removed_count += 1
    print(f"[CLEANUP] Removed {removed_count} old/watermarked/template raster images from assets/images/")


if __name__ == '__main__':
    run()
