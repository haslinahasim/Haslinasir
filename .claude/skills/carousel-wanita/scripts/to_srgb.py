#!/usr/bin/env python3
"""Convert a photo (e.g. iPhone Display P3) to sRGB, keeping colours true.

Usage: python3 to_srgb.py <input.jpg> <output.jpg>

Always run this BEFORE cropping/blurring a photo with PIL: PIL drops the
embedded ICC profile on save, which makes skin tones and clothes look
washed out or shifted.
"""
import io
import sys

from PIL import Image, ImageCms, ImageOps

src, dst = sys.argv[1], sys.argv[2]
im = ImageOps.exif_transpose(Image.open(src))
icc = im.info.get('icc_profile')
im = im.convert('RGB')
if icc:
    srgb = ImageCms.createProfile('sRGB')
    im = ImageCms.profileToProfile(
        im, ImageCms.ImageCmsProfile(io.BytesIO(icc)), srgb,
        renderingIntent=ImageCms.Intent.PERCEPTUAL, outputMode='RGB')
out_icc = ImageCms.ImageCmsProfile(ImageCms.createProfile('sRGB')).tobytes()
im.save(dst, quality=95, icc_profile=out_icc)
print(f'{src} -> {dst} (sRGB, {im.size[0]}x{im.size[1]})')
