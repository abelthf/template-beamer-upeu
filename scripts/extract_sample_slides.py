#!/usr/bin/env python3
"""
Script para extraer páginas de muestra del PDF como imágenes PNG
"""
import fitz  # PyMuPDF
import sys

def extract_pages_as_images(pdf_path, output_dir, pages):
    """Extract specific pages from PDF as PNG images"""
    doc = fitz.open(pdf_path)
    
    for page_num in pages:
        if page_num > len(doc):
            print(f"Warning: Page {page_num} exceeds document length")
            continue
        
        page = doc[page_num - 1]  # 0-indexed
        mat = fitz.Matrix(2, 2)  # 2x zoom for better quality
        pix = page.get_pixmap(matrix=mat)
        
        output_file = f"{output_dir}/slide-{page_num:02d}.png"
        pix.save(output_file)
        print(f"Extracted page {page_num} -> {output_file}")
    
    doc.close()

if __name__ == "__main__":
    pdf_file = "main.pdf"
    output_directory = "docs/screenshots"
    
    # Páginas a extraer: portada, tabla, bloques, gráfico
    sample_pages = [1, 13, 16, 19]
    
    extract_pages_as_images(pdf_file, output_directory, sample_pages)
    print(f"\nExtracted {len(sample_pages)} sample slides to {output_directory}/")
