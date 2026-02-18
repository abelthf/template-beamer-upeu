from __future__ import annotations

import hashlib
from pathlib import Path

import fitz  # PyMuPDF

ROOT = Path(__file__).resolve().parents[1]
PDF_PATH = ROOT / "PLANTILLA PPT - 2026.pdf"
BG_PATH = ROOT / "fondo_upeu.png"


def sha1_bytes(data: bytes) -> str:
    return hashlib.sha1(data).hexdigest()


def main() -> None:
    doc = fitz.open(PDF_PATH)
    print(f"pages: {doc.page_count}")

    sizes = []
    for i in range(doc.page_count):
        page = doc.load_page(i)
        rect = page.rect
        sizes.append((float(rect.width), float(rect.height)))

    unique_sizes = sorted(set(sizes))
    print(f"unique_page_sizes: {len(unique_sizes)}")
    for s in unique_sizes[:10]:
        print("  ", s)

    # Extract text per page
    texts: list[str] = []
    for i in range(doc.page_count):
        page = doc.load_page(i)
        texts.append(page.get_text("text").strip())

    (ROOT / "extracted_text.txt").write_text(
        "\n\n===== PAGE BREAK =====\n\n".join(texts), encoding="utf-8"
    )
    print("wrote: extracted_text.txt")

    # Scan embedded images
    bg_bytes = BG_PATH.read_bytes() if BG_PATH.exists() else b""
    bg_sha1 = sha1_bytes(bg_bytes) if bg_bytes else None
    if bg_sha1:
        print(f"bg_sha1: {bg_sha1}")

    images: dict[int, tuple[str | None, int, str]] = {}
    for i in range(doc.page_count):
        page = doc.load_page(i)
        for img in page.get_images(full=True):
            xref = int(img[0])
            if xref in images:
                continue
            base = doc.extract_image(xref)
            data = base["image"]
            ext = base.get("ext")
            images[xref] = (ext, len(data), sha1_bytes(data))

    print(f"unique_embedded_images: {len(images)}")
    if bg_sha1:
        matches = [xref for xref, v in images.items() if v[2] == bg_sha1]
        print(f"matches_bg: {matches}")

    sample = list(images.items())[:20]
    for xref, (ext, ln, h) in sample:
        print(f"  xref={xref} ext={ext} len={ln} sha1={h}")


if __name__ == "__main__":
    main()
