"""Read the lowest bit of one colour channel, row by row.
Usage: python3 extract_lsb.py picture.png [channel] [bytes]
The first bit read becomes the highest bit of each byte. Needs Pillow."""
import sys
from PIL import Image

name = sys.argv[1]
channel = sys.argv[2] if len(sys.argv) > 2 else "R"
count = int(sys.argv[3]) if len(sys.argv) > 3 else 64

with Image.open(name) as im:
    values = im.convert("RGB").getchannel(channel).tobytes()

out = bytearray()
for start in range(0, count * 8, 8):
    byte = 0
    for value in values[start:start + 8]:
        byte = byte * 2 + (value & 1)
    out.append(byte)

print("hex ", out[:16].hex(" "))
print("text", "".join(chr(b) if 32 <= b < 127 else "." for b in out))
