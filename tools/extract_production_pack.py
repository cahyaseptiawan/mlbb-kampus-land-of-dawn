#!/usr/bin/env python3
"""
Ekstraktor Paket Produksi — Drama Kampus Universitas Land of Dawn (70 Part)

Fungsi:
1. Membaca file naskah `scripts/arc-XX/part-XX.md`.
2. Memisahkan dialog/narasi secara OTOMATIS per pembicara ke file teks terpisah:
   - `vo_NARATOR.txt` (Khusus Pembaca Narasi — tidak akan pernah tercampur karakter!)
   - `vo_LESLEY.txt`, `vo_GUSION.txt`, `vo_CHOU.txt`, dst.
   - Menandai mana baris `(BATIN)` yang butuh efek audio Light Reverb.
3. Mengekspor `shotlist_prompts.csv` berisi daftar Scene, Klip, Prompt Gambar, Prompt Video I2V,
   dan kolom checklist QC Anti-Glitch untuk dibuka di Excel / Google Sheets.

Cara pakai (PowerShell / Terminal):
    python tools/extract_production_pack.py scripts/arc-01/part-01.md
    python tools/extract_production_pack.py --all
"""

import csv
import re
import sys
from pathlib import Path
from collections import defaultdict


VO_LINE_RE = re.compile(
    r"^\s*-\s*\*\*\[VO:\s*([^\]]+)\]\*\*\s*(?:\*\(([^)]*)\)\*)?\s*:\s*(.+)$"
)
SCENE_RE = re.compile(r"^##\s+(SCENE\s+\d+:.+)$")
PROMPT_HEADER_RE = re.compile(
    r"^\s*-\s*\*\*Prompt\s+(Gambar|Video)\s*\(([^)]+)\)\s*:\*\*"
)


def sanitize_filename(name: str) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9_]+", "_", name.strip().upper())
    return cleaned.strip("_")


def parse_script(md_path: Path):
    text = md_path.read_text(encoding="utf-8")
    lines = text.splitlines()

    vo_by_speaker = defaultdict(list)
    full_audio_order = []
    prompts = []

    current_scene = "INTRO"
    i = 0
    seq_no = 1

    while i < len(lines):
        line = lines[i]

        scene_match = SCENE_RE.match(line)
        if scene_match:
            current_scene = scene_match.group(1).strip()
            i += 1
            continue

        vo_match = VO_LINE_RE.match(line)
        if vo_match:
            raw_speaker = vo_match.group(1).strip()
            direction = (vo_match.group(2) or "").strip()
            spoken = vo_match.group(3).strip().strip('"')

            is_batin = "(BATIN)" in raw_speaker.upper()
            base_speaker = re.sub(r"\s*\(BATIN\)\s*", "", raw_speaker, flags=re.IGNORECASE).strip()
            speaker_key = sanitize_filename(base_speaker)

            entry = {
                "seq": seq_no,
                "scene": current_scene,
                "speaker": base_speaker,
                "speaker_key": speaker_key,
                "is_batin": is_batin,
                "direction": direction,
                "text": spoken,
            }
            vo_by_speaker[speaker_key].append(entry)
            full_audio_order.append(entry)
            seq_no += 1
            i += 1
            continue

        prompt_match = PROMPT_HEADER_RE.match(line)
        if prompt_match:
            prompt_type = prompt_match.group(1).strip()
            clip_label = prompt_match.group(2).strip()
            # Capture next fenced code block
            j = i + 1
            while j < len(lines) and not lines[j].strip().startswith("```"):
                j += 1
            if j < len(lines):
                j += 1
                block_lines = []
                while j < len(lines) and not lines[j].strip().startswith("```"):
                    block_lines.append(lines[j])
                    j += 1
                prompts.append(
                    {
                        "scene": current_scene,
                        "type": prompt_type,
                        "clip": clip_label,
                        "prompt": " ".join(x.strip() for x in block_lines).strip(),
                    }
                )
                i = j + 1
                continue

        i += 1

    return vo_by_speaker, full_audio_order, prompts


def export_part(md_path: Path, output_root: Path):
    part_name = md_path.stem
    out_dir = output_root / part_name
    out_dir.mkdir(parents=True, exist_ok=True)

    vo_by_speaker, full_audio_order, prompts = parse_script(md_path)

    # 1. Export per-speaker VO files (100% separated Narrator vs Characters)
    for speaker_key, entries in vo_by_speaker.items():
        vo_file = out_dir / f"vo_{speaker_key}.txt"
        content_lines = [
            f"=== FILE VO TERPISAH: {speaker_key} ({part_name.upper()}) ===",
            f"Total Baris: {len(entries)}",
            "PENTING: Gunakan 1 model suara khusus untuk file ini saja agar tidak tertukar.",
            "=" * 64,
            "",
        ]
        for e in entries:
            batin_tag = " [EFEK: LIGHT REVERB / SUARA HATI - MULUT TERTUTUP]" if e["is_batin"] else ""
            if speaker_key == "NARATOR":
                batin_tag = " [NARATOR - MULUT KARAKTER HARUS TERTUTUP]"
            content_lines.append(f"[{e['seq']:02d}] ({e['scene']}){batin_tag}")
            if e["direction"]:
                content_lines.append(f"     Arahan Emosi : {e['direction']}")
            content_lines.append(f"     Teks VO      : {e['text']}")
            content_lines.append("")
        vo_file.write_text("\n".join(content_lines), encoding="utf-8")

    # 2. Export master timeline audio order CSV
    audio_csv = out_dir / "timeline_audio_vo.csv"
    with audio_csv.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(["No", "Scene", "Pembicara_VO", "Jenis", "Arahan_Emosi", "Teks_VO", "Warna_Subtitel", "Status_Audio"])
        for e in full_audio_order:
            jenis = "NARASI" if e["speaker_key"] == "NARATOR" else ("BATIN_ECHO" if e["is_batin"] else "DIALOG_LIPSYNC")
            warna = "Kuning Emas (#FFD54F)" if e["speaker_key"] == "NARATOR" else f"Putih + Badge [{e['speaker']}]"
            writer.writerow([e["seq"], e["scene"], e["speaker"], jenis, e["direction"], e["text"], warna, "[ ] Belum"])

    # 3. Export visual & I2V shotlist CSV
    shot_csv = out_dir / "shotlist_prompts.csv"
    with shot_csv.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(["No", "Scene", "Tipe_Prompt", "Klip", "Prompt_Siap_Copy", "QC_Anti_Glitch"])
        for idx, p in enumerate(prompts, start=1):
            writer.writerow([idx, p["scene"], p["type"], p["clip"], p["prompt"], "[ ] Wajah/Eyepatch/Jari Aman"])

    print(f"[OK] {md_path.name} -> {out_dir} ({len(vo_by_speaker)} file VO terpisah, {len(prompts)} prompt visual/video)")


def build_arc_books(repo_root: Path):
    """Menghasilkan file Buku Naskah Narasi & Dialog bersih per Arc agar mudah dibaca & didubbing."""
    for arc_dir in sorted((repo_root / "scripts").glob("arc-*")):
        part_files = sorted(arc_dir.glob("part-*.md"))
        if not part_files:
            continue
        arc_label = arc_dir.name.upper().replace("-", "_")
        book_path = arc_dir / f"NARASI_DIALOG_FULL_{arc_label}.md"
        lines_out = [
            f"# Buku Naskah Narasi & Dialog — {arc_dir.name.upper()} (Siap Dubbing / VO)",
            "",
            "> File ini berisi **khusus Narasi (`[VO: NARATOR]`) dan Dialog Karakter (`[VO: KARAKTER]`)** yang sudah dipisahkan jelas tanpa teks prompt teknis, agar kamu dan pengisi suara/TTS bisa langsung membaca alurnya dari awal sampai akhir Arc.",
            "",
            "---",
            "",
        ]
        for pf in part_files:
            first_line = pf.read_text(encoding="utf-8").splitlines()[0].lstrip("# ").strip()
            _, full_audio_order, _ = parse_script(pf)
            lines_out.append(f"## {first_line}")
            lines_out.append("")
            last_scene = None
            for e in full_audio_order:
                if e["scene"] != last_scene:
                    lines_out.append(f"### {e['scene']}")
                    last_scene = e["scene"]
                tag = "VO: NARATOR" if e["speaker_key"] == "NARATOR" else (
                    f"VO: {e['speaker']} (BATIN — ECHO)" if e["is_batin"] else f"VO: {e['speaker']}"
                )
                emo = f" *({e['direction']})*" if e["direction"] else ""
                lines_out.append(f"- **[{tag}]**{emo}: \"{e['text']}\"")
            lines_out.append("")
            lines_out.append("---")
            lines_out.append("")
        book_path.write_text("\n".join(lines_out), encoding="utf-8")
        print(f"[OK] Buku Narasi & Dialog dibuat: {book_path}")


def main():
    repo_root = Path(__file__).resolve().parent.parent
    output_root = repo_root / "output"

    if len(sys.argv) < 2:
        print("Pemakaian:")
        print("  python tools/extract_production_pack.py scripts/arc-01/part-01.md")
        print("  python tools/extract_production_pack.py --all")
        sys.exit(1)

    if sys.argv[1] == "--all":
        script_files = sorted((repo_root / "scripts").glob("arc-*/part-*.md"))
        if not script_files:
            print("Tidak ada file part-*.md ditemukan.")
            sys.exit(1)
        for sf in script_files:
            export_part(sf, output_root)
        build_arc_books(repo_root)
    else:
        target = Path(sys.argv[1])
        if not target.is_absolute():
            target = (Path.cwd() / target).resolve()
        if not target.exists():
            print(f"File tidak ditemukan: {target}")
            sys.exit(1)
        export_part(target, output_root)


if __name__ == "__main__":
    main()
