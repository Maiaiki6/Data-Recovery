import os
import argparse
import logging
from PIL import Image

JPEG_HEADERS = [b'\xff\xd8\xff\xe0', b'\xff\xd8\xff\xe1']
JPEG_END = b'\xff\xd9'

def recover_images(drive, output_dir, sector_size=512):
    os.makedirs(output_dir, exist_ok=True)
    logging.basicConfig(filename="recovery.log", level=logging.INFO,
                        format="%(asctime)s - %(message)s")
    
    rcvd, offs, drec, fileN = 0, 0, False, None

    with open(drive, "rb") as fileD:
        byte = fileD.read(sector_size)
        while byte:
            for header in JPEG_HEADERS:
                found = byte.find(header)
                if found >= 0:
                    drec = True
                    out_path = os.path.join(output_dir, f"img_{rcvd}.jpg")
                    fileN = open(out_path, "wb")
                    fileN.write(byte[found:])
                    logging.info(f"JPG found @ {hex(found + sector_size * offs)}")
                    break

            if drec:
                bfind = byte.find(JPEG_END)
                if bfind >= 0:
                    fileN.write(byte[:bfind+2])
                    fileD.seek((offs+1) * sector_size)
                    fileN.close()
                    logging.info(f"Saved img_{rcvd}.jpg")
                    drec, rcvd = False, rcvd + 1
                else:
                    fileN.write(byte)

            byte = fileD.read(sector_size)
            offs += 1

        if drec and fileN:  # Handle incomplete file at end
            fileN.close()
            logging.warning(f"Incomplete JPEG saved as img_{rcvd}.jpg")

    print(f"\n[+] Recovery complete. {rcvd} image(s) saved to '{output_dir}'")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="JPEG File Carver")
    parser.add_argument("drive", help="Drive path e.g. \\\\.\\G:")
    parser.add_argument("-o", "--output", default="recovered")
    parser.add_argument("-s", "--size", type=int, default=512)
    args = parser.parse_args()
    recover_images(args.drive, args.output, args.size)