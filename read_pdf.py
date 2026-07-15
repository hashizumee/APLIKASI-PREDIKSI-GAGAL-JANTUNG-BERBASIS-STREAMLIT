import fitz

def read_pdf(file_path):
    doc = fitz.open(file_path)
    text = ""
    for page in doc:
        text += page.get_text()
    
    with open("pdf_text.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print("Saved to pdf_text.txt")

if __name__ == "__main__":
    read_pdf("CONTOH LAPORAN PROYEK AKHIR PRAKTIKUM DATA MINING 2025.pdf")
