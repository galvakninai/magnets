# lulaa magnet: Blender alpha PNG frames -> opaque WebP on pure white (the page is #fff, so it looks the same and weighs ~7x less).
# Usage: python3 towebp.py <in_dir> <out_dir> <w> <h> [quality] [feather]
# feather (v2, 15/12): fraction of the short side over which alpha fades to 0 at every edge, so corners and edges are pure #FFFFFF
# (no shadow-catcher grey, no hard cut where a bead crosses the frame edge). 0 = off (v1 behaviour).
import sys, os
from PIL import Image, ImageChops, ImageDraw, ImageFilter
src, dst, W, H = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
Q = int(sys.argv[5]) if len(sys.argv) > 5 else 78
FE = float(sys.argv[6]) if len(sys.argv) > 6 else 0
os.makedirs(dst, exist_ok=True); n = 0; tot = 0; mask = None
for f in sorted(x for x in os.listdir(src) if x.endswith('.png')):
    im = Image.open(os.path.join(src, f)).convert('RGBA')
    if FE > 0:
        if mask is None or mask.size != im.size:
            w, h = im.size; b = int(min(w, h) * FE)
            mask = Image.new('L', im.size, 0); ImageDraw.Draw(mask).rectangle((b, b, w - 1 - b, h - 1 - b), fill=255)
            mask = mask.filter(ImageFilter.GaussianBlur(b / 2.2))
            ImageDraw.Draw(mask).rectangle((0, 0, w - 1, h - 1), outline=0, width=2)
        r, g, bl, a = im.split(); im = Image.merge('RGBA', (r, g, bl, ImageChops.multiply(a, mask)))
    bg = Image.new('RGBA', im.size, (255, 255, 255, 255)); bg.alpha_composite(im)
    out = os.path.join(dst, f[:-4] + '.webp'); bg.convert('RGB').resize((W, H), Image.LANCZOS).save(out, 'WEBP', quality=Q, method=6)
    n += 1; tot += os.path.getsize(out)
print('converted', n, 'frames,', tot // 1024, 'KB total')
