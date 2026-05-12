import os

SECTOR_SIZE = 512
OUTPUT_FILE = "fake_drive.img"

# A minimal valid JPEG (1x1 white pixel)
FAKE_JPEG = b''.join([
    b'\xff\xd8\xff\xe0\x00\x10\x4a\x46\x49\x46\x00\x01',  # JFIF header
    b'\x01\x00\x00\x01\x00\x01\x00\x00',
    b'\xff\xdb\x00\x43\x00' + b'\x10' * 64,               # Quantization table
    b'\xff\xc0\x00\x0b\x08\x00\x01\x00\x01\x01\x01\x11\x00',
    b'\xff\xc4\x00\x1f\x00' + b'\x00' * 29,
    b'\xff\xda\x00\x08\x01\x01\x00\x00\x3f\x00\x7f\xa4',
    b'\xff\xd9'                                            # EOI — end marker
])

with open(OUTPUT_FILE, "wb") as f:
    f.write(b'\x00' * SECTOR_SIZE * 5)       # Empty sectors before
    f.write(FAKE_JPEG)
    f.write(b'\x00' * SECTOR_SIZE * 3)       # Gap between images
    f.write(FAKE_JPEG)                        # Second image
    f.write(b'\x00' * SECTOR_SIZE * 5)       # Trailing empty space

print(f"[+] Fake drive created: {OUTPUT_FILE}")
