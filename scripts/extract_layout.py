from __future__ import annotations

import json
from pathlib import Path

import fitz  # PyMuPDF

ROOT = Path(__file__).resolve().parents[1]
PDF_PATH = ROOT / "PLANTILLA PPT - 2026.pdf"
OUT_PATH = ROOT / "comparisons" / "layout_keypages.json"

KEY_PAGES_1BASED = [2, 3, 5, 7, 13, 22]


def norm(s: str) -> str:
    return " ".join((s or "").split())


def main() -> None:
    doc = fitz.open(PDF_PATH)

    result: dict[str, object] = {
        "page_count": doc.page_count,
        "pages": {},
    }

    for pno in KEY_PAGES_1BASED:
        page = doc.load_page(pno - 1)
        w = float(page.rect.width)
        h = float(page.rect.height)
        d = page.get_text("dict")

        blocks_out = []
        for b in d.get("blocks", []):
            if b.get("type") != 0:
                continue
            bbox = b.get("bbox")
            lines_out = []
            for ln in b.get("lines", []):
                spans_out = []
                for sp in ln.get("spans", []):
                    text = norm(sp.get("text", ""))
                    if not text:
                        continue
                    spans_out.append(
                        {
                            "text": text,
                            "size": sp.get("size"),
                            "font": sp.get("font"),
                            "color": sp.get("color"),
                            "bbox": sp.get("bbox"),
                        }
                    )
                if spans_out:
                    lines_out.append({"bbox": ln.get("bbox"), "spans": spans_out})

            if lines_out:
                blocks_out.append({"bbox": bbox, "lines": lines_out})

        result["pages"][str(pno)] = {
            "width": w,
            "height": h,
            "blocks": blocks_out,
        }

    OUT_PATH.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"wrote: {OUT_PATH}")


if __name__ == "__main__":
    main()
