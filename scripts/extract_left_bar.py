#!/usr/bin/env python3
"""Extract left bar dimensions from PDF page 2."""

import fitz  # PyMuPDF

pdf_path = "PLANTILLA PPT - 2026.pdf"
doc = fitz.open(pdf_path)

# Page 2 (index 1)
page = doc[1]
page_rect = page.rect
print(f"Page 2 size: {page_rect.width:.2f} x {page_rect.height:.2f}")

# Get drawings (paths/shapes)
drawings = page.get_drawings()
print(f"\nFound {len(drawings)} drawings on page 2\n")

# Look for rectangles on the left side
left_rects = []
for i, drawing in enumerate(drawings):
    rect = drawing.get("rect")
    if rect and rect.x0 < 100:  # Left side of page
        fill_color = drawing.get("fill", None)
        stroke_color = drawing.get("color", None)
        items = drawing.get("items", [])
        print(f"Drawing {i}:")
        print(f"  Rect: x0={rect.x0:.2f}, y0={rect.y0:.2f}, x1={rect.x1:.2f}, y1={rect.y1:.2f}")
        print(f"  Width: {rect.width:.2f}, Height: {rect.height:.2f}")
        print(f"  Fill: {fill_color}")
        print(f"  Stroke: {stroke_color}")
        print(f"  Type: {drawing.get('type')}")
        
        # Check for rounded corners in items
        if items:
            print(f"  Items ({len(items)}):")
            for item_type, *coords in items:
                print(f"    {item_type}: {coords[:4] if len(coords) > 4 else coords}")
        print()

doc.close()
