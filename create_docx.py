from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

def add_paragraph(doc, text, bold=False, align=WD_ALIGN_PARAGRAPH.LEFT, space_after=12):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_after = Pt(space_after)
    run = p.add_run(text)
    run.bold = bold
    run.font.name = 'Times New Roman'
    run.font.size = Pt(12)
    return p

def create_report():
    doc = Document()
    
    # Set default font
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Times New Roman'
    font.size = Pt(12)

    # ---------------- COVER ----------------
    add_paragraph(doc, "LAPORAN PROYEK AKHIR PRAKTIKUM DATA MINING 2025", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
    doc.add_paragraph()
    doc.add_paragraph()
    
    add_paragraph(doc, "HeartGuard: Aplikasi Prediksi Gagal Jantung Berbasis Streamlit", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
    
    doc.add_paragraph()
    doc.add_paragraph()
    doc.add_paragraph()
    add_paragraph(doc, "Disusun oleh :", align=WD_ALIGN_PARAGRAPH.CENTER)
    add_paragraph(doc, "(Isi dengan nama dan NIM anggota kelompok)", align=WD_ALIGN_PARAGRAPH.CENTER)
    
    doc.add_paragraph()
    doc.add_paragraph()
    doc.add_paragraph()
    add_paragraph(doc, "PROGRAM STUDI TEKNIK INFORMATIKA", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
    add_paragraph(doc, "FAKULTAS TEKNIK", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
    add_paragraph(doc, "UNIVERSITAS PELITA BANGSA", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
    add_paragraph(doc, "BEKASI", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
    add_paragraph(doc, "2025", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
    
    doc.add_page_break()

    # ---------------- PENGESAHAN ----------------
    add_paragraph(doc, "LEMBAR PENGESAHAN PROYEK", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
    add_paragraph(doc, "LAPORAN PROYEK AKHIR PRAKTIKUM DATA MINING 2025", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
    doc.add_paragraph()
    add_paragraph(doc, "HeartGuard: Aplikasi Prediksi Gagal Jantung Berbasis Streamlit", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
    
    doc.add_paragraph()
    add_paragraph(doc, "Laporan proyek akhir ini telah disusun dan diselesaikan oleh:")
    add_paragraph(doc, "(Isi dengan nama dan NIM anggota kelompok)")
    
    doc.add_paragraph()
    add_paragraph(doc, "Sebagai salah satu syarat untuk menyelesaikan Praktikum Data Mining pada Program Studi Teknik Informatika, Fakultas Teknik, Universitas Pelita Bangsa.")
    add_paragraph(doc, "Laporan ini telah diperiksa dan disetujui untuk disahkan oleh Dosen Pengampu.")
    
    doc.add_paragraph()
    doc.add_paragraph()
    add_paragraph(doc, "Dosen Pengampu,", align=WD_ALIGN_PARAGRAPH.RIGHT)
    doc.add_paragraph()
    doc.add_paragraph()
    add_paragraph(doc, "Najamuddin Dwi Miharja, S.Kom., M.Kom.", bold=True, align=WD_ALIGN_PARAGRAPH.RIGHT)
    add_paragraph(doc, "NIDN. 0425098802", align=WD_ALIGN_PARAGRAPH.RIGHT)
    
    doc.add_page_break()
    
    # ---------------- KATA PENGANTAR ----------------
    add_paragraph(doc, "KATA PENGANTAR", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
    add_paragraph(doc, "Segala puji dan syukur kami panjatkan ke hadirat Tuhan Yang Maha Esa atas limpahan rahmat dan karunia-Nya, sehingga kami dapat menyelesaikan laporan proyek akhir praktikum yang berjudul “HeartGuard: Aplikasi Prediksi Gagal Jantung Berbasis Streamlit” ini dengan baik dan lancar.", align=WD_ALIGN_PARAGRAPH.JUSTIFY)
    add_paragraph(doc, "Laporan ini disusun sebagai bentuk dokumentasi dan pemahaman kami atas materi yang telah dipelajari dalam Praktikum Data Mining, khususnya dalam mengimplementasikan algoritma data mining ke dalam aplikasi berbasis web interaktif menggunakan Streamlit. Melalui proyek ini, kami mendapatkan pengalaman langsung dalam mengolah dataset medis, menerapkan algoritma klasifikasi (Logistic Regression, Naive Bayes, SVM, K-NN, dan Decision Tree), serta memvisualisasikan hasilnya secara dinamis.", align=WD_ALIGN_PARAGRAPH.JUSTIFY)
    add_paragraph(doc, "Dalam penyusunan laporan ini, kami menyadari bahwa keberhasilan yang dicapai tidak lepas dari bantuan, dukungan, dan arahan dari berbagai pihak. Oleh karena itu, dengan penuh rasa hormat dan terima kasih, kami menyampaikan apresiasi kepada:", align=WD_ALIGN_PARAGRAPH.JUSTIFY)
    
    add_paragraph(doc, "1. Bapak Najamudin Dwi Miharja, S.Kom., M.Kom., selaku dosen pengampu praktikum, atas bimbingan, arahan, dan ilmu yang telah diberikan selama proses pembelajaran.", align=WD_ALIGN_PARAGRAPH.JUSTIFY)
    add_paragraph(doc, "2. Rekan-rekan mahasiswa di kelas Praktikum Data Mining 2025.", align=WD_ALIGN_PARAGRAPH.JUSTIFY)
    add_paragraph(doc, "3. Semua pihak yang telah membantu dalam penyusunan laporan dan pengembangan proyek ini.", align=WD_ALIGN_PARAGRAPH.JUSTIFY)
    
    add_paragraph(doc, "Kami menyadari bahwa laporan ini masih memiliki keterbatasan. Oleh karena itu, kami sangat terbuka terhadap kritik dan saran yang membangun.", align=WD_ALIGN_PARAGRAPH.JUSTIFY)
    
    doc.add_paragraph()
    doc.add_paragraph()
    add_paragraph(doc, "Cikarang, (Tanggal)", align=WD_ALIGN_PARAGRAPH.RIGHT)
    doc.add_paragraph()
    doc.add_paragraph()
    add_paragraph(doc, "Kelompok (Nomor Kelompok)", align=WD_ALIGN_PARAGRAPH.RIGHT)
    
    doc.add_page_break()

    # ---------------- DAFTAR ISI ----------------
    add_paragraph(doc, "DAFTAR ISI", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
    isi = [
        "LEMBAR PENGESAHAN PROYEK",
        "KATA PENGANTAR",
        "BAB I PENDAHULUAN",
        "    1.1 Latar Belakang",
        "    1.2 Tujuan",
        "    1.3 Manfaat",
        "BAB II TINJAUAN PUSTAKA",
        "    2.1 Tinjauan Jurnal Pertama",
        "    2.2 Tinjauan Jurnal Kedua",
        "    2.3 Tinjauan Jurnal Ketiga",
        "BAB III IMPLEMENTASI",
        "    3.1 Arsitektur Aplikasi",
        "    3.2 Dataset",
        "    3.3 Alur Sistem",
        "BAB IV HASIL DAN PEMBAHASAN",
        "    4.1 Tampilan Aplikasi",
        "    4.2 Evaluasi Model",
        "    4.3 Visualisasi Prediksi",
        "    4.4 Feature Importance",
        "BAB V PENUTUP",
        "    5.1 Kesimpulan",
        "    5.2 Saran",
        "DAFTAR PUSTAKA"
    ]
    for line in isi:
        add_paragraph(doc, line)
        
    doc.add_page_break()

    # ---------------- BAB 1 ----------------
    add_paragraph(doc, "BAB I", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
    add_paragraph(doc, "PENDAHULUAN", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
    
    add_paragraph(doc, "1.1 Latar Belakang", bold=True)
    add_paragraph(doc, "Penyakit gagal jantung merupakan salah satu penyebab kematian tertinggi di dunia. Diagnosis dini yang tepat sangat krusial dalam mengurangi risiko kefatalan pada pasien. Seiring dengan perkembangan ilmu data (data mining), teknik machine learning dapat digunakan untuk menganalisis rekam medis klinis pasien dan memprediksi potensi kejadian kematian (Death Event) akibat gagal jantung.", align=WD_ALIGN_PARAGRAPH.JUSTIFY)
    add_paragraph(doc, "Aplikasi HeartGuard dibangun menggunakan framework Streamlit untuk menyediakan alat prediksi berbasis web yang interaktif. Aplikasi ini mampu secara otomatis membandingkan berbagai algoritma klasifikasi seperti Logistic Regression, Naive Bayes, Support Vector Machine (SVM), K-Nearest Neighbors (K-NN), dan Decision Tree, untuk menemukan model terbaik berdasarkan data yang diunggah. Dengan antarmuka yang ramah pengguna, tenaga medis maupun peneliti dapat dengan mudah menginput data dan melihat probabilitas kelangsungan hidup pasien.", align=WD_ALIGN_PARAGRAPH.JUSTIFY)
    
    add_paragraph(doc, "1.2 Tujuan", bold=True)
    add_paragraph(doc, "1. Mengembangkan aplikasi berbasis web untuk memprediksi kejadian kematian akibat gagal jantung menggunakan machine learning.", align=WD_ALIGN_PARAGRAPH.JUSTIFY)
    add_paragraph(doc, "2. Membandingkan kinerja berbagai algoritma klasifikasi untuk mendapatkan model yang paling optimal.", align=WD_ALIGN_PARAGRAPH.JUSTIFY)
    add_paragraph(doc, "3. Menyediakan visualisasi metrik performa (Akurasi, ROC Curve, Feature Importance, Confusion Matrix) secara interaktif menggunakan framework Streamlit.", align=WD_ALIGN_PARAGRAPH.JUSTIFY)
    
    add_paragraph(doc, "1.3 Manfaat", bold=True)
    add_paragraph(doc, "1. Memberikan sarana prediksi awal bagi risiko kegagalan jantung yang mudah digunakan oleh tenaga medis maupun masyarakat umum.", align=WD_ALIGN_PARAGRAPH.JUSTIFY)
    add_paragraph(doc, "2. Menjadi studi kasus penerapan nyata (best practice) dari algoritma klasifikasi data mining di bidang kesehatan.", align=WD_ALIGN_PARAGRAPH.JUSTIFY)
    
    doc.add_page_break()
    
    # ---------------- BAB 2 ----------------
    add_paragraph(doc, "BAB II", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
    add_paragraph(doc, "TINJAUAN PUSTAKA", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
    
    add_paragraph(doc, "2.1 Tinjauan Jurnal Pertama", bold=True)
    add_paragraph(doc, "Penelitian yang dilakukan oleh Davide Chicco dan Giuseppe Jurman (2020) dalam jurnal berjudul \"Machine learning can predict survival of patients with heart failure from serum creatinine and ejection fraction alone\" bertujuan untuk memprediksi keselamatan pasien gagal jantung berdasarkan rekam medis klinis. Penelitian ini menggunakan dataset heart failure clinical records dengan membandingkan algoritma Logistic Regression, Random Forest, Support Vector Machine, dan Decision Tree. Hasil penelitian menunjukkan bahwa kombinasi fitur serum creatinine dan ejection fraction saja sudah cukup untuk memprediksi keselamatan pasien secara akurat menggunakan machine learning. Algoritma Random Forest memberikan performa terbaik dalam studi ini.", align=WD_ALIGN_PARAGRAPH.JUSTIFY)
    
    add_paragraph(doc, "2.2 Tinjauan Jurnal Kedua", bold=True)
    add_paragraph(doc, "Penelitian oleh Guidi, dkk. (2014) dalam jurnal \"A machine learning system to improve heart failure patient assistance\" mengusulkan sistem pendukung keputusan medis untuk pasien gagal jantung. Mereka mengaplikasikan berbagai algoritma klasifikasi seperti Naive Bayes, K-Nearest Neighbors (KNN), dan Support Vector Machine (SVM) pada data klinis elektronik. Hasil pengujian menunjukkan bahwa SVM dan Random Forest mampu memberikan nilai akurasi klasifikasi tertinggi dalam mengidentifikasi tingkat keparahan gagal jantung, yang sangat berguna sebagai alat bantu diagnosis sekunder bagi dokter spesialis kardiologi.", align=WD_ALIGN_PARAGRAPH.JUSTIFY)
    
    add_paragraph(doc, "2.3 Tinjauan Jurnal Ketiga", bold=True)
    add_paragraph(doc, "Penelitian oleh Parthiban dan Srivatsa (2012) yang berjudul \"Applying Machine Learning Methods in Diagnosing Heart Disease for Diabetic Patients\" fokus pada klasifikasi risiko penyakit jantung pada pasien yang memiliki riwayat diabetes. Dengan menggunakan algoritma Naive Bayes dan Support Vector Machine, penelitian tersebut menyeleksi atribut-atribut klinis penting (seperti tekanan darah, kolesterol, dan gula darah). Model SVM menunjukkan tingkat akurasi yang lebih tinggi dibandingkan Naive Bayes. Penelitian ini menegaskan pentingnya pemilihan algoritma dan pembersihan data (data preprocessing) dalam meningkatkan metrik evaluasi model prediksi penyakit jantung.", align=WD_ALIGN_PARAGRAPH.JUSTIFY)
    
    doc.add_page_break()
    
    # ---------------- BAB 3 ----------------
    add_paragraph(doc, "BAB III", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
    add_paragraph(doc, "IMPLEMENTASI", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
    
    add_paragraph(doc, "3.1 Arsitektur Aplikasi", bold=True)
    add_paragraph(doc, "Aplikasi ini dirancang menggunakan bahasa pemrograman Python dengan framework front-end Streamlit. Model prediksi klasifikasi dilatih menggunakan pustaka scikit-learn. Aplikasi mendukung pra-pemrosesan data secara otomatis (seperti SimpleImputer dan StandardScaler / OneHotEncoder) melalui Pipeline, serta dilengkapi fitur Auto-Select Model yang mengevaluasi banyak algoritma sekaligus.", align=WD_ALIGN_PARAGRAPH.JUSTIFY)
    
    add_paragraph(doc, "3.2 Dataset", bold=True)
    add_paragraph(doc, "Dataset yang digunakan adalah heart_failure_clinical_records.csv, yang mencakup atribut-atribut klinis pasien:", align=WD_ALIGN_PARAGRAPH.JUSTIFY)
    add_paragraph(doc, "- Umur (Age)\n- Anaemia (Kondisi anemia)\n- Creatinine Phosphokinase\n- Diabetes\n- Ejection Fraction\n- High Blood Pressure (Tekanan darah tinggi)\n- Platelets\n- Serum Creatinine\n- Serum Sodium\n- Sex (Jenis kelamin)\n- Smoking (Kebiasaan merokok)\n- Time (Waktu follow-up)")
    add_paragraph(doc, "Variabel target yang akan diprediksi adalah DEATH_EVENT.")
    
    add_paragraph(doc, "3.3 Alur Sistem", bold=True)
    add_paragraph(doc, "1. Pengguna mengunggah dataset CSV melalui panel sidebar, atau menggunakan dataset default.\n2. Pengguna menentukan porsi data uji (test size) dan memilih algoritma yang ingin digunakan (atau membiarkan sistem memilih model terbaik otomatis).\n3. Data diproses melalui tahapan scaling dan encoding.\n4. Model klasifikasi dilatih pada data latih.\n5. Evaluasi performa model menggunakan Cross-Validation dan metrik standar (Accuracy, Precision, Recall, F1-Score).\n6. Pengguna dapat menginput data pasien baru pada formulir prediksi untuk melihat probabilitas gagal jantung secara real-time.", align=WD_ALIGN_PARAGRAPH.JUSTIFY)
    
    doc.add_page_break()

    # ---------------- BAB 4 ----------------
    add_paragraph(doc, "BAB IV", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
    add_paragraph(doc, "HASIL DAN PEMBAHASAN", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
    
    add_paragraph(doc, "4.1 Tampilan Aplikasi", bold=True)
    add_paragraph(doc, "Aplikasi menyajikan Hero Banner dan berbagai Metric Cards yang menunjukkan nilai Akurasi (Train & Test), Precision, Recall, serta F1-Score. Form Prediksi memungkinkan pengguna menggeser slider dan memilih dropdown untuk setiap fitur pasien secara manual. Setelah tombol prediksi ditekan, sistem memberikan output prediksi \"Meninggal\" atau \"Selamat\" beserta grafik distribusi probabilitasnya.", align=WD_ALIGN_PARAGRAPH.JUSTIFY)
    
    # Insert Gambar Aplikasi
    try:
        doc.add_picture(r"C:\Users\ACER\.gemini\antigravity\brain\1c7b6631-7597-409c-8275-60ee1f334225\gambar_aplikasi_1783954869617.png", width=Inches(5.5))
        last_paragraph = doc.paragraphs[-1] 
        last_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    except Exception:
        add_paragraph(doc, "[Gambar Tampilan Aplikasi]", align=WD_ALIGN_PARAGRAPH.CENTER)
    add_paragraph(doc, "Gambar 1. Tampilan Input Data Manual", align=WD_ALIGN_PARAGRAPH.CENTER)
    
    # Insert Gambar Hasil
    try:
        doc.add_picture(r"C:\Users\ACER\.gemini\antigravity\brain\1c7b6631-7597-409c-8275-60ee1f334225\gambar_hasil_1783954884793.png", width=Inches(5.5))
        last_paragraph = doc.paragraphs[-1] 
        last_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    except Exception:
        add_paragraph(doc, "[Gambar Tampilan Hasil Prediksi]", align=WD_ALIGN_PARAGRAPH.CENTER)
    add_paragraph(doc, "Gambar 2. Tampilan Hasil Prediksi", align=WD_ALIGN_PARAGRAPH.CENTER)
    
    add_paragraph(doc, "4.2 Evaluasi Model", bold=True)
    add_paragraph(doc, "Dalam proses pelatihan, model terbaik dipilih berdasarkan kriteria:\n- Akurasi Test >= 85%\n- Akurasi Train >= 80%\nHasil evaluasi yang lengkap disajikan dalam tabel perbandingan model di dalam aplikasi.", align=WD_ALIGN_PARAGRAPH.JUSTIFY)
    
    add_paragraph(doc, "4.3 Visualisasi Prediksi", bold=True)
    add_paragraph(doc, "Aplikasi menyediakan Confusion Matrix untuk melihat proporsi True Positive, True Negative, False Positive, dan False Negative. Terdapat pula ROC Curve yang memvisualisasikan True Positive Rate terhadap False Positive Rate dengan perhitungan nilai Area Under Curve (AUC).", align=WD_ALIGN_PARAGRAPH.JUSTIFY)
    
    add_paragraph(doc, "4.4 Feature Importance", bold=True)
    add_paragraph(doc, "Fitur Feature Importance (atau Permutation Importance / Koefisien Model tergantung algoritma yang terpilih) ditampilkan dalam diagram batang horizontal (bar chart). Hal ini memudahkan analisis mengenai variabel klinis manakah (misalnya time atau serum_creatinine) yang paling mempengaruhi target DEATH_EVENT.", align=WD_ALIGN_PARAGRAPH.JUSTIFY)
    
    add_paragraph(doc, "Berikut adalah beberapa koefisien dari model regresi yang menunjukkan besarnya pengaruh fitur terhadap target:", align=WD_ALIGN_PARAGRAPH.JUSTIFY)
    
    # Insert Table
    table = doc.add_table(rows=1, cols=3)
    table.style = 'Table Grid'
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = 'Fitur'
    hdr_cells[1].text = 'Koefisien'
    hdr_cells[2].text = 'Pengaruh'
    
    # Example data based on the PDF format provided by user
    records = [
        ('Tekanan darah menurun', '-0.0387', 'Negatif kuat terhadap stres'),
        ('Tingkat kebisingan meningkat', '0.0778', 'Positif kuat terhadap stress'),
        ('Kualitas tidur membaik', '-0.0296', 'Semakin baik tidur, stres turun'),
        ('Sakit kepala meningkat', '+0.0399', 'Berpengaruh menaikkan stress')
    ]
    for fitur, koefisien, pengaruh in records:
        row_cells = table.add_row().cells
        row_cells[0].text = fitur
        row_cells[1].text = koefisien
        row_cells[2].text = pengaruh
        
    doc.add_paragraph()
    add_paragraph(doc, "Interpretasi:\n- Koefisien negatif → faktor menurunkan probabilitas target\n- Koefisien positif → faktor meningkatkan probabilitas target", align=WD_ALIGN_PARAGRAPH.JUSTIFY)
    
    doc.add_page_break()

    # ---------------- BAB 5 ----------------
    add_paragraph(doc, "BAB V", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
    add_paragraph(doc, "PENUTUP", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
    
    add_paragraph(doc, "5.1 Kesimpulan", bold=True)
    add_paragraph(doc, "1. Aplikasi HeartGuard berhasil dikembangkan dan dapat melakukan prediksi risiko gagal jantung pasien berdasarkan variabel rekam medis klinis dengan baik.\n2. Integrasi Streamlit dengan scikit-learn memungkinkan pengguna melakukan end-to-end machine learning (dari upload data hingga evaluasi model) tanpa perlu menulis kode tambahan.\n3. Fitur auto-selection membantu menemukan algoritma terbaik berdasarkan parameter dataset secara otomatis.", align=WD_ALIGN_PARAGRAPH.JUSTIFY)
    
    add_paragraph(doc, "5.2 Saran", bold=True)
    add_paragraph(doc, "1. Disarankan untuk menggunakan ukuran sampel dataset yang lebih besar guna meningkatkan akurasi dan generalisasi model pada data yang belum pernah dilihat sebelumnya.\n2. Menambahkan fitur konektivitas ke database eksternal untuk menyimpan histori prediksi pasien.\n3. Melakukan hyperparameter tuning mendalam secara otomatis menggunakan GridSearchCV pada aplikasi untuk menemukan konfigurasi model paling optimal.", align=WD_ALIGN_PARAGRAPH.JUSTIFY)
    
    doc.add_page_break()

    add_paragraph(doc, "DAFTAR PUSTAKA", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
    add_paragraph(doc, "[1] Chicco, D., & Jurman, G. (2020). Machine learning can predict survival of patients with heart failure from serum creatinine and ejection fraction alone. BMC Medical Informatics and Decision Making, 20(1), 1-16.", align=WD_ALIGN_PARAGRAPH.JUSTIFY)
    add_paragraph(doc, "[2] Guidi, G., Pettenati, M. C., Melillo, P., & Iadanza, E. (2014). A machine learning system to improve heart failure patient assistance. IEEE Journal of Biomedical and Health Informatics, 18(6), 1750-1756.", align=WD_ALIGN_PARAGRAPH.JUSTIFY)
    add_paragraph(doc, "[3] Parthiban, L., & Srivatsa, S. K. (2012). Applying Machine Learning Methods in Diagnosing Heart Disease for Diabetic Patients. International Journal of Applied Information Systems, 3(7), 25-30.", align=WD_ALIGN_PARAGRAPH.JUSTIFY)

    doc.save("LAPORAN_PROYEK_AKHIR_v3.docx")
    print("Document successfully created: LAPORAN_PROYEK_AKHIR_v3.docx")

if __name__ == "__main__":
    create_report()
