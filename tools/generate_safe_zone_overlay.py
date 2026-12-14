#!/usr/bin/env python3
"""
Generator Overlay PNG Transparan Safe Zone YouTube Shorts / TikTok / Reels (1080 x 1920)
Tanpa ketergantungan library eksternal (pure Python stdlib: struct + zlib).

Cara pakai di CapCut / Premiere Pro:
1. Masukkan `assets/youtube_shorts_safe_zone_1080x1920.png` ke track video PALING ATAS.
2. Pastikan wajah utama, Badge Karakter, dan Subtitel berada di dalam kotak HIJAU (Area Aman).
3. Hapus atau matikan layer overlay ini tepat sebelum render final!
"""

import struct
import zlib
from pathlib import Path


WIDTH = 1080
HEIGHT = 1920

# Safe zone universal (YouTube Shorts + TikTok + Reels)
TOP_UNSAFE = 288
BOTTOM_UNSAFE = 672
LEFT_UNSAFE = 65
RIGHT_UNSAFE = 205

SAFE_X1 = LEFT_UNSAFE
SAFE_X2 = WIDTH - RIGHT_UNSAFE        # 875
SAFE_Y1 = TOP_UNSAFE                  # 288
SAFE_Y2 = HEIGHT - BOTTOM_UNSAFE      # 1248

# Zona panduan subtitel & hook di dalam area aman
HOOK_Y1, HOOK_Y2 = 320, 420
BADGE_Y1, BADGE_Y2 = 980, 1050
SUB_Y1, SUB_Y2 = 1090, 1225


def write_png_rgba(filepath: Path, width: int, height: int, rows_rgba: list):
    def make_chunk(chunk_type: bytes, data: bytes) -> bytes:
        chunk = chunk_type + data
        return struct.pack(">I", len(data)) + chunk + struct.pack(">I", zlib.crc32(chunk) & 0xFFFFFFFF)

    signature = b"\x89PNG\r\n\x1a\n"
    ihdr = struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0)

    raw_data = bytearray()
    for row in rows_rgba:
        raw_data.append(0)  # filter type 0 (None)
        raw_data.extend(row)

    compressed = zlib.compress(bytes(raw_data), level=6)
    png_bytes = (
        signature
        + make_chunk(b"IHDR", ihdr)
        + make_chunk(b"IDAT", compressed)
        + make_chunk(b"IEND", b"")
    )
    filepath.write_bytes(png_bytes)


def build_safe_zone_png(out_path: Path):
    red_tint = bytes([220, 40, 40, 95])        # Area berbahaya (ketutup UI)
    green_border = bytes([40, 230, 120, 230])  # Garis batas area aman
    yellow_line = bytes([255, 213, 79, 200])   # Zona Hook & Subtitel
    cyan_line = bytes([64, 196, 255, 200])     # Zona Badge Nama Karakter
    transparent = bytes([0, 0, 0, 0])

    # Pre-build common horizontal row templates for super fast generation
    full_red_row = red_tint * WIDTH

    def make_middle_row(y: int) -> bytes:
        row = bytearray(WIDTH * 4)
        # Left unsafe
        row[0 : SAFE_X1 * 4] = red_tint * SAFE_X1
        # Right unsafe
        row[SAFE_X2 * 4 : WIDTH * 4] = red_tint * (WIDTH - SAFE_X2)

        # Safe zone borders (4px thick)
        is_top_bottom_border = (SAFE_Y1 <= y < SAFE_Y1 + 4) or (SAFE_Y2 - 4 <= y < SAFE_Y2)
        if is_top_bottom_border:
            row[SAFE_X1 * 4 : SAFE_X2 * 4] = green_border * (SAFE_X2 - SAFE_X1)
        else:
            # Left & right green vertical border lines
            row[SAFE_X1 * 4 : (SAFE_X1 + 4) * 4] = green_border * 4
            row[(SAFE_X2 - 4) * 4 : SAFE_X2 * 4] = green_border * 4

            # Dashed horizontal guides inside safe zone for Hook, Badge, Subtitle
            guide_color = None
            if y in (HOOK_Y1, HOOK_Y1 + 1, HOOK_Y2, HOOK_Y2 + 1, SUB_Y1, SUB_Y1 + 1, SUB_Y2, SUB_Y2 + 1):
                guide_color = yellow_line
            elif y in (BADGE_Y1, BADGE_Y1 + 1, BADGE_Y2, BADGE_Y2 + 1):
                guide_color = cyan_line

            if guide_color is not None:
                for x in range(SAFE_X1 + 10, SAFE_X2 - 10):
                    if (x // 16) % 2 == 0:
                        idx = x * 4
                        row[idx : idx + 4] = guide_color

        return bytes(row)

    rows = []
    for y in range(HEIGHT):
        if y < SAFE_Y1 or y >= SAFE_Y2:
            rows.append(full_red_row)
        else:
            rows.append(make_middle_row(y))

    out_path.parent.mkdir(parents=True, exist_ok=True)
    write_png_rgba(out_path, WIDTH, HEIGHT, rows)
    print(f"[OK] Safe zone PNG transparan berhasil dibuat: {out_path} ({WIDTH}x{HEIGHT})")


if __name__ == "__main__":
    repo_root = Path(__file__).resolve().parent.parent
    build_safe_zone_png(repo_root / "assets" / "youtube_shorts_safe_zone_1080x1920.png")
