from __future__ import annotations

from pathlib import Path

import fitz  # PyMuPDF

ROOT = Path(__file__).resolve().parents[1]
PDF_PATH = ROOT / "PLANTILLA PPT - 2026.pdf"
OUT_DIR = ROOT / "assets" / "extracted"

KEY_PAGES = [2, 3, 5, 7, 13, 22]


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    pdf = fitz.open(PDF_PATH)

    written: dict[int, Path] = {}

    def write_image(xref: int) -> Path:
        if xref in written:
            return written[xref]
        base = pdf.extract_image(xref)
        ext = base.get("ext", "bin")
        data = base["image"]
        path = OUT_DIR / f"x{xref}.{ext}"
        path.write_bytes(data)
        written[xref] = path
        return path

    for pno in KEY_PAGES:
        page = pdf.load_page(pno - 1)
        imgs = page.get_images(full=True)
        print(f"page {pno}: images={len(imgs)}")
        for img in imgs:
            xref = int(img[0])
            path = write_image(xref)
            rects = page.get_image_rects(xref)
            rects_s = [
                (round(r.x0, 2), round(r.y0, 2), round(r.x1, 2), round(r.y1, 2))
                for r in rects
            ]
            print(f"  xref {xref} file {path.as_posix()} rects {rects_s}")


if __name__ == "__main__":
    main()
