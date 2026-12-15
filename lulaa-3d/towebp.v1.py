# lulaa magnet: Blender alpha PNG frames -> opaque WebP on pure white (the page is #fff, so it looks the same and weighs ~7x less).
# Usage: python3 towebp.py <in_dir> <out_dir> <w> <h> [quality]
import sys, os
from PIL import Image
src, dst, W, H = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); Q = int(sys.argv[5]) if len(sys.argv) > 5 else 78
os.makedirs(dst, exist_ok=True); n = 0; tot = 0
for f in sorted(x for x in os.listdir(src) if x.endswith('.png')):
    im = Image.open(os.path.join(src, f)).convert('RGBA'); bg = Image.new('RGBA', im.size, (255, 255, 255, 255)); bg.alpha_composite(im)
    out = os.path.join(dst, f[:-4] + '.webp'); bg.convert('RGB').resize((W, H), Image.LANCZOS).save(out, 'WEBP', quality=Q, method=6)
    n += 1; tot += os.path.getsize(out)
print('converted', n, 'frames,', tot // 1024, 'KB total')
