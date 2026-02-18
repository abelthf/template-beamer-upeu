from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import fitz  # PyMuPDF
from PIL import Image, ImageChops, ImageEnhance

ROOT = Path(__file__).resolve().parents[1]
ORIG_PDF = ROOT / "PLANTILLA PPT - 2026.pdf"
GEN_PDF = ROOT / "main.pdf"
OUT_DIR = ROOT / "comparisons"


@dataclass(frozen=True)
class PageSpec:
    page_1based: int
    label: str


# Key slides to compare (1-based page numbers)
KEY_PAGES: list[PageSpec] = [
    PageSpec(2, "cover"),
    PageSpec(3, "section_presentacion"),
    PageSpec(5, "indice"),
    PageSpec(7, "meditacion_contenido"),
    PageSpec(13, "explica_contenido"),
    PageSpec(22, "gracias"),
]


def render_page(doc: fitz.Document, page_1based: int, width_px: int = 1920) -> Image.Image:
    page = doc.load_page(page_1based - 1)
    rect = page.rect
    scale = width_px / rect.width
    mat = fitz.Matrix(scale, scale)
    pix = page.get_pixmap(matrix=mat, alpha=False)
    return Image.frombytes("RGB", (pix.width, pix.height), pix.samples)


def save(img: Image.Image, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    img.save(path, format="PNG", optimize=True)


def absdiff(a: Image.Image, b: Image.Image) -> Image.Image:
    # Ensure same size
    if a.size != b.size:
        b = b.resize(a.size, resample=Image.Resampling.LANCZOS)
    d = ImageChops.difference(a, b)
    # Boost visibility
    d = ImageEnhance.Contrast(d).enhance(3.0)
    d = ImageEnhance.Brightness(d).enhance(1.2)
    return d


def side_by_side(a: Image.Image, b: Image.Image) -> Image.Image:
    if a.size != b.size:
        b = b.resize(a.size, resample=Image.Resampling.LANCZOS)
    w, h = a.size
    out = Image.new("RGB", (w * 2, h), (255, 255, 255))
    out.paste(a, (0, 0))
    out.paste(b, (w, 0))
    return out


def mean_abs_error(a: Image.Image, b: Image.Image) -> float:
    if a.size != b.size:
        b = b.resize(a.size, resample=Image.Resampling.LANCZOS)
    d = ImageChops.difference(a, b)
    # average over all channels
    hist = d.histogram()  # 256*3
    total_pixels = a.size[0] * a.size[1] * 3
    acc = 0
    for val in range(256):
        acc += val * (hist[val] + hist[val + 256] + hist[val + 512])
    return acc / total_pixels


def main() -> None:
    if not ORIG_PDF.exists():
        raise SystemExit(f"Missing: {ORIG_PDF}")
    if not GEN_PDF.exists():
        raise SystemExit(f"Missing: {GEN_PDF}")

    orig = fitz.open(ORIG_PDF)
    gen = fitz.open(GEN_PDF)

    report_lines: list[str] = []

    for spec in KEY_PAGES:
        o = render_page(orig, spec.page_1based)
        g = render_page(gen, spec.page_1based)

        o_path = OUT_DIR / f"p{spec.page_1based:02d}_{spec.label}_orig.png"
        g_path = OUT_DIR / f"p{spec.page_1based:02d}_{spec.label}_gen.png"
        s_path = OUT_DIR / f"p{spec.page_1based:02d}_{spec.label}_side.png"
        d_path = OUT_DIR / f"p{spec.page_1based:02d}_{spec.label}_diff.png"

        save(o, o_path)
        save(g, g_path)
        save(side_by_side(o, g), s_path)
        save(absdiff(o, g), d_path)

        mae = mean_abs_error(o, g)
        report_lines.append(f"p{spec.page_1based:02d} {spec.label}: MAE={mae:.3f}")

    (OUT_DIR / "report.txt").write_text("\n".join(report_lines) + "\n", encoding="utf-8")
    print("\n".join(report_lines))
    print(f"Wrote: {OUT_DIR / 'report.txt'}")


if __name__ == "__main__":
    main()
