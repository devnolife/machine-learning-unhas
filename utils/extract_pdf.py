"""
Script untuk mengekstrak teks dari PDF
"""
import pdfplumber

pdf_path = "Exercise_27_5_Machine_Learning.pdf"

print("="*80)
print("EKSTRAKSI PDF")
print("="*80)
print()

with pdfplumber.open(pdf_path) as pdf:
    print(f"Total halaman: {len(pdf.pages)}")
    print()
    
    for i, page in enumerate(pdf.pages):
        print(f"\n{'='*80}")
        print(f"HALAMAN {i+1}")
        print(f"{'='*80}\n")
        text = page.extract_text()
        print(text)
        print()
