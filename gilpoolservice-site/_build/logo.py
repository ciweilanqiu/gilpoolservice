# -*- coding: utf-8 -*-
"""Turn the supplied JPG logo into web assets: transparent PNG, sized variants,
favicons and a social share card. Keeps every file small enough not to hurt LCP."""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

SRC = "/mnt/user-data/uploads/72d12a20-981d-11f1-807c-432868560423__1_.jpg"
OUT = "dist/assets/img"


def knockout(path):
    """Remove the white page background without leaving a halo.
    Flood fill from the corners so white INSIDE the logo (the chrome letters,
    the seagulls, the star) is preserved, then feather the cut edge."""
    rgb = Image.open(path).convert("RGB")
    w, h = rgb.size
    work = rgb.copy()
    magic = (255, 0, 255)
    for seed in [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1),
                 (w // 2, 0), (w // 2, h - 1), (0, h // 2), (w - 1, h // 2)]:
        try:
            ImageDraw.floodfill(work, seed, magic, thresh=42)
        except ValueError:
            pass

    a = np.array(work)
    bg = (a[:, :, 0] == 255) & (a[:, :, 1] == 0) & (a[:, :, 2] == 255)

    alpha = np.where(bg, 0, 255).astype(np.uint8)
    am = Image.fromarray(alpha, "L")
    # Feather: blur the mask, then push it back so the logo does not shrink.
    am = am.filter(ImageFilter.GaussianBlur(0.9))
    arr = np.array(am).astype(np.int16)
    arr = np.clip((arr - 90) * 2.6, 0, 255).astype(np.uint8)
    # Kill leftover white fringe: where a pixel is nearly white AND partially
    # transparent, drop it the rest of the way.
    src = np.array(rgb).astype(np.int16)
    nearwhite = src.min(axis=2) > 236
    arr = np.where(nearwhite & (arr < 250), 0, arr).astype(np.uint8)

    out = rgb.convert("RGBA")
    out.putalpha(Image.fromarray(arr, "L"))
    return out.crop(out.getbbox())


def save_png(im, path, maxw, colors=200):
    c = im.copy()
    c.thumbnail((maxw, maxw), Image.LANCZOS)
    # Quantize while keeping alpha (FASTOCTREE is the only method that does).
    q = c.quantize(colors=colors, method=Image.FASTOCTREE, dither=Image.FLOYDSTEINBERG)
    q.save(path, optimize=True)
    return os.path.getsize(path), c.size


def build():
    os.makedirs(OUT, exist_ok=True)
    logo = knockout(SRC)
    report = []

    report.append(("logo-128.png",) + save_png(logo, f"{OUT}/gil-pool-service-logo-128.png", 128, 128))
    report.append(("logo-256.png",) + save_png(logo, f"{OUT}/gil-pool-service-logo-256.png", 256, 180))
    report.append(("logo.png",) + save_png(logo, f"{OUT}/gil-pool-service-logo.png", 640, 220))

    # square icons on transparent canvas
    for size, name, colors in [(180, "apple-touch-icon.png", 160),
                               (64, "favicon.png", 96),
                               (512, "icon-512.png", 220)]:
        c = logo.copy()
        c.thumbnail((size, size), Image.LANCZOS)
        canvas = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        canvas.paste(c, ((size - c.width) // 2, (size - c.height) // 2), c)
        q = canvas.quantize(colors=colors, method=Image.FASTOCTREE)
        q.save(f"{OUT}/{name}", optimize=True)
        report.append((name, os.path.getsize(f"{OUT}/{name}"), (size, size)))

    # ---- 1200x630 social share card on the deep water gradient
    W, H = 1200, 630
    grad = np.zeros((H, W, 3), dtype=np.uint8)
    for y in range(H):
        t = y / H
        grad[y, :, 0] = int(4 + t * 12)
        grad[y, :, 1] = int(18 + t * 44)
        grad[y, :, 2] = int(31 + t * 72)
    og = Image.fromarray(grad, "RGB")

    mark = logo.copy()
    mark.thumbnail((420, 420), Image.LANCZOS)
    og.paste(mark, (78, (H - mark.height) // 2), mark)

    d = ImageDraw.Draw(og)

    def font(sz):
        for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
                  "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
            if os.path.exists(p):
                return ImageFont.truetype(p, sz)
        return ImageFont.load_default()

    x = 548
    d.text((x, 168), "GIL POOL SERVICE", font=font(54), fill=(255, 255, 255))
    d.text((x, 244), "Clean.   Clear.   Reliable.", font=font(28), fill=(140, 230, 255))
    d.rectangle([x, 300, x + 78, 304], fill=(245, 133, 31))
    d.text((x, 334), "Weekly pool service across", font=font(25), fill=(197, 219, 233))
    d.text((x, 370), "Seminole County, Florida", font=font(25), fill=(197, 219, 233))
    d.text((x, 436), "(407) 687-6710", font=font(40), fill=(245, 133, 31))
    og.save(f"{OUT}/og-gil-pool-service.png", optimize=True)
    report.append(("og-card.png", os.path.getsize(f"{OUT}/og-gil-pool-service.png"), (W, H)))

    for n, s, dim in report:
        print("  %-28s %7.1f KB  %s" % (n, s / 1024, dim))


if __name__ == "__main__":
    build()
