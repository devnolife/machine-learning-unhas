"""
Generate Word Document Report dengan Hasil Aktual dari Dataset
"""
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import os

# Data hasil aktual dari eksekusi
ACTUAL_RESULTS = {
    'total_obs': 1095,
    'inclass_count': 39,
    'online_count': 1056,
    'inclass_female': 26,
    'inclass_male': 13,
    'online_female': 222,
    'online_male': 834,
    'total_female': 248,
    'total_male': 847,
    'chi2': 42.1599,
    'p_value': 0.0000,
    'accuracy': 78.54,
    'sensitivity': 10.48,
    'specificity': 98.47,
    'precision': 66.67,
    'f1_score': 18.12,
    'prevalence_female': 22.65,
    'prevalence_male': 77.35,
    'inclass_prop_female': 66.67,
    'inclass_prop_male': 33.33,
    'online_prop_female': 21.02,
    'online_prop_male': 78.98,
    'tp': 26,
    'tn': 834,
    'fp': 13,
    'fn': 222
}

def set_cell_background(cell, fill):
    """Set background color untuk cell tabel"""
    shading_elm = OxmlElement('w:shd')
    shading_elm.set(qn('w:fill'), fill)
    cell._element.get_or_add_tcPr().append(shading_elm)

def add_styled_heading(doc, text, level=1):
    """Tambahkan heading dengan styling"""
    heading = doc.add_heading(text, level=level)
    if level == 1:
        heading.runs[0].font.color.rgb = RGBColor(31, 71, 136)
        heading.runs[0].font.size = Pt(18)
    elif level == 2:
        heading.runs[0].font.color.rgb = RGBColor(46, 92, 138)
        heading.runs[0].font.size = Pt(14)
    return heading

def add_formatted_paragraph(doc, text, bold=False, italic=False, indent=False):
    """Tambahkan paragraph dengan formatting"""
    p = doc.add_paragraph()
    if indent:
        p.paragraph_format.left_indent = Inches(0.5)
    run = p.add_run(text)
    run.font.size = Pt(11)
    run.font.name = 'Calibri'
    if bold:
        run.bold = True
    if italic:
        run.italic = True
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    return p

def create_table_with_header(doc, headers, data, col_widths=None):
    """Buat tabel dengan header styling"""
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = 'Light Grid Accent 1'
    
    # Header row
    header_cells = table.rows[0].cells
    for i, header in enumerate(headers):
        header_cells[i].text = header
        # Style header
        header_cells[i].paragraphs[0].runs[0].font.bold = True
        header_cells[i].paragraphs[0].runs[0].font.color.rgb = RGBColor(255, 255, 255)
        header_cells[i].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
        set_cell_background(header_cells[i], '1F4788')
    
    # Data rows
    for row_data in data:
        row_cells = table.add_row().cells
        for i, cell_data in enumerate(row_data):
            row_cells[i].text = str(cell_data)
            row_cells[i].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    return table

def create_word_report():
    """Membuat laporan Word dengan hasil aktual"""
    
    doc = Document()
    
    # Set default font
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Calibri'
    font.size = Pt(11)
    
    # ========================================================================
    # COVER PAGE
    # ========================================================================
    
    # Logo / Title
    title = doc.add_heading('EXERCISE 27.5', level=0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title.runs[0].font.color.rgb = RGBColor(31, 71, 136)
    title.runs[0].font.size = Pt(28)
    title.runs[0].font.bold = True
    
    subtitle = doc.add_heading('Introduction to Machine Learning', level=1)
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    subtitle.runs[0].font.color.rgb = RGBColor(46, 92, 138)
    
    doc.add_paragraph()  # Space
    
    # Info table
    info_table = doc.add_table(rows=6, cols=2)
    info_table.style = 'Light Grid Accent 1'
    
    info_data = [
        ('Mata Kuliah', 'Algoritma Kecerdasan Buatan'),
        ('Program', 'S2 Teknik Informatika'),
        ('Semester', 'Awal 2025/2026'),
        ('Chapter', '27 - Introduction to Machine Learning'),
        ('Tanggal', 'November 11, 2025'),
        ('Dataset', 'reported_heights.csv (Data Aktual)'),
    ]
    
    for i, (label, value) in enumerate(info_data):
        row = info_table.rows[i]
        row.cells[0].text = label
        row.cells[1].text = value
        row.cells[0].paragraphs[0].runs[0].font.bold = True
        set_cell_background(row.cells[0], 'E8F0F7')
    
    doc.add_paragraph()
    
    # Author info
    author = doc.add_paragraph()
    author.add_run('Dibuat oleh: ').bold = True
    author.add_run('Devnolife\n')
    author.add_run('Program: ').bold = True
    author.add_run('S2 Teknik Informatika\n')
    author.add_run('Universitas: ').bold = True
    author.add_run('Universitas Hasanuddin')
    author.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_page_break()
    
    # ========================================================================
    # 1. PENDAHULUAN
    # ========================================================================
    
    add_styled_heading(doc, '1. Pendahuluan', level=1)
    
    intro_text = f"""Laporan ini menyajikan solusi untuk Exercise 27.5 dari Chapter 27: Introduction to Machine Learning. Latihan ini fokus pada penggunaan dataset reported_heights untuk memprediksi jenis kelamin mahasiswa berdasarkan variabel type (kehadiran in-class vs online).

Dataset dikumpulkan dari tiga kelas yang diajarkan di Departemen Ilmu Komputer dan Biostatistik, serta secara remote melalui Extension School. Kelas biostatistik diajarkan pada tahun 2016 bersama dengan versi online yang ditawarkan oleh Extension School. Pada tanggal 25 Januari 2016 pukul 8:15 AM, selama salah satu kuliah, instruktur meminta mahasiswa untuk mengisi kuesioner jenis kelamin dan tinggi badan. Mahasiswa online mengisi survei selama beberapa hari setelah kuliah diposting online."""
    
    add_formatted_paragraph(doc, intro_text)
    
    # ========================================================================
    # 2. DESKRIPSI DATASET
    # ========================================================================
    
    add_styled_heading(doc, '2. Deskripsi Dataset', level=1)
    
    add_formatted_paragraph(doc, f'Dataset berisi {ACTUAL_RESULTS["total_obs"]} observasi dengan struktur sebagai berikut:')
    
    # Tabel struktur dataset
    dataset_headers = ['Variabel', 'Tipe', 'Deskripsi']
    dataset_data = [
        ['time_stamp', 'Datetime', 'Timestamp saat survei diisi'],
        ['sex', 'Kategorikal', 'Jenis kelamin mahasiswa (Male/Female) - Target variabel'],
        ['type', 'Kategorikal', 'Tipe mahasiswa (inclass/online) - Predictor'],
        ['height', 'Numerik', 'Tinggi badan yang dilaporkan (dalam inci)'],
    ]
    create_table_with_header(doc, dataset_headers, dataset_data)
    
    doc.add_paragraph()
    
    # Distribusi data
    dist_p = doc.add_paragraph()
    dist_p.add_run('Distribusi Data:\n').bold = True
    dist_p.add_run(f'• In-class: {ACTUAL_RESULTS["inclass_count"]} mahasiswa ({ACTUAL_RESULTS["inclass_count"]/ACTUAL_RESULTS["total_obs"]*100:.1f}%)\n')
    dist_p.add_run(f'• Online: {ACTUAL_RESULTS["online_count"]} mahasiswa ({ACTUAL_RESULTS["online_count"]/ACTUAL_RESULTS["total_obs"]*100:.1f}%)')
    
    doc.add_page_break()
    
    # ========================================================================
    # 3. QUESTION 1 - STATISTIK RINGKASAN
    # ========================================================================
    
    add_styled_heading(doc, '3. Question 1: Statistik Ringkasan', level=1)
    
    q1_p = doc.add_paragraph()
    q1_p.add_run('Pertanyaan: ').bold = True
    q1_p.add_run('Tunjukkan statistik ringkasan yang mengindikasikan bahwa variabel type bersifat prediktif terhadap sex.')
    
    q1_answer = doc.add_paragraph()
    q1_answer.add_run('Jawaban:\n').bold = True
    q1_answer.add_run('Untuk menentukan apakah variabel type bersifat prediktif terhadap sex, kami memeriksa hubungan antara dua variabel kategorikal ini menggunakan tabel kontingensi dan uji chi-square.')
    
    add_styled_heading(doc, '3.1 Tabel Kontingensi', level=2)
    
    # Contingency table
    contingency_headers = ['Type', 'Female', 'Male', 'Total']
    contingency_data = [
        ['inclass', ACTUAL_RESULTS['inclass_female'], ACTUAL_RESULTS['inclass_male'], ACTUAL_RESULTS['inclass_count']],
        ['online', ACTUAL_RESULTS['online_female'], ACTUAL_RESULTS['online_male'], ACTUAL_RESULTS['online_count']],
        ['Total', ACTUAL_RESULTS['total_female'], ACTUAL_RESULTS['total_male'], ACTUAL_RESULTS['total_obs']],
    ]
    table = create_table_with_header(doc, contingency_headers, contingency_data)
    # Highlight total row
    total_row = table.rows[-1]
    for cell in total_row.cells:
        set_cell_background(cell, 'E8F0F7')
        cell.paragraphs[0].runs[0].font.bold = True
    
    add_styled_heading(doc, '3.2 Proporsi berdasarkan Type', level=2)
    
    # Proportions table
    proportions_headers = ['Type', '% Female', '% Male']
    proportions_data = [
        ['inclass', f'{ACTUAL_RESULTS["inclass_prop_female"]:.2f}%', f'{ACTUAL_RESULTS["inclass_prop_male"]:.2f}%'],
        ['online', f'{ACTUAL_RESULTS["online_prop_female"]:.2f}%', f'{ACTUAL_RESULTS["online_prop_male"]:.2f}%'],
    ]
    create_table_with_header(doc, proportions_headers, proportions_data)
    
    add_styled_heading(doc, '3.3 Uji Chi-Square untuk Independensi', level=2)
    
    chi_p = doc.add_paragraph('Kami melakukan uji chi-square untuk menentukan apakah ada hubungan yang signifikan secara statistik antara type dan sex:\n\n')
    chi_p.add_run('Hipotesis:\n').bold = True
    chi_p.add_run('• H₀ (Null): Type dan sex adalah independen\n')
    chi_p.add_run('• H₁ (Alternative): Type dan sex memiliki asosiasi\n')
    
    # Chi-square results
    chi_headers = ['Statistik', 'Nilai']
    chi_data = [
        ['Chi-square (χ²)', f'{ACTUAL_RESULTS["chi2"]:.4f}'],
        ['p-value', f'{ACTUAL_RESULTS["p_value"]:.4f}'],
        ['Degrees of freedom', '1'],
        ['Significance level', 'α = 0.05'],
    ]
    create_table_with_header(doc, chi_headers, chi_data)
    
    doc.add_paragraph()
    
    conclusion_p = doc.add_paragraph()
    conclusion_p.add_run('Kesimpulan: ').bold = True
    conclusion_p.add_run(f'Karena p-value ({ACTUAL_RESULTS["p_value"]:.4f}) < α (0.05), kami menolak hipotesis null. Terdapat bukti statistik yang ')
    conclusion_p.add_run('sangat kuat').bold = True
    conclusion_p.add_run(f' bahwa variabel type bersifat prediktif terhadap sex. Secara spesifik, mahasiswa in-class didominasi oleh ')
    conclusion_p.add_run('perempuan').bold = True
    conclusion_p.add_run(f' ({ACTUAL_RESULTS["inclass_prop_female"]:.1f}%), sementara mahasiswa online didominasi oleh ')
    conclusion_p.add_run('laki-laki').bold = True
    conclusion_p.add_run(f' ({ACTUAL_RESULTS["online_prop_male"]:.1f}%).')
    
    doc.add_page_break()
    
    # ========================================================================
    # 4. QUESTION 2 - MODEL PREDIKSI
    # ========================================================================
    
    add_styled_heading(doc, '4. Question 2: Model Prediksi', level=1)
    
    q2_p = doc.add_paragraph()
    q2_p.add_run('Pertanyaan: ').bold = True
    q2_p.add_run('Alih-alih menggunakan height untuk memprediksi sex, gunakan variabel type.')
    
    q2_answer = doc.add_paragraph()
    q2_answer.add_run('Jawaban:\n').bold = True
    q2_answer.add_run('Kami membangun model prediksi sederhana berdasarkan majority class dalam setiap kategori type.')
    
    add_styled_heading(doc, '4.1 Aturan Prediksi', level=2)
    
    add_formatted_paragraph(doc, 'Berdasarkan analisis data training kami, kami menetapkan aturan prediksi berikut:')
    
    # Prediction rule table
    prediction_headers = ['Type', 'Prediksi', 'Rasional']
    prediction_data = [
        ['inclass', 'Female', f'{ACTUAL_RESULTS["inclass_prop_female"]:.1f}% mahasiswa in-class adalah perempuan'],
        ['online', 'Male', f'{ACTUAL_RESULTS["online_prop_male"]:.1f}% mahasiswa online adalah laki-laki'],
    ]
    create_table_with_header(doc, prediction_headers, prediction_data)
    
    add_styled_heading(doc, '4.2 Implementasi Python', level=2)
    
    code_p = doc.add_paragraph()
    code_run = code_p.add_run("""# Hitung majority class untuk setiap type
inclass_majority = dat[dat['type'] == 'inclass']['sex'].mode()[0]  # Female
online_majority = dat[dat['type'] == 'online']['sex'].mode()[0]    # Male

def predict_sex(type_value):
    if type_value == 'inclass':
        return inclass_majority  # Female
    else:
        return online_majority   # Male

# Terapkan prediksi
dat['y_hat'] = dat['type'].apply(predict_sex)""")
    code_run.font.name = 'Courier New'
    code_run.font.size = Pt(9)
    code_p.paragraph_format.left_indent = Inches(0.5)
    code_p.paragraph_format.space_before = Pt(6)
    code_p.paragraph_format.space_after = Pt(6)
    
    doc.add_page_break()
    
    # ========================================================================
    # 5. QUESTION 3 - CONFUSION MATRIX
    # ========================================================================
    
    add_styled_heading(doc, '5. Question 3: Confusion Matrix', level=1)
    
    q3_p = doc.add_paragraph()
    q3_p.add_run('Pertanyaan: ').bold = True
    q3_p.add_run('Tampilkan confusion matrix untuk prediksi.')
    
    q3_answer = doc.add_paragraph()
    q3_answer.add_run('Jawaban:\n').bold = True
    q3_answer.add_run('Confusion matrix memberikan rincian detail dari prediksi yang benar dan salah:')
    
    # Confusion matrix table
    cm_headers = ['', 'Prediksi Female', 'Prediksi Male']
    cm_data = [
        ['Aktual Female', ACTUAL_RESULTS['tp'], ACTUAL_RESULTS['fn']],
        ['Aktual Male', ACTUAL_RESULTS['fp'], ACTUAL_RESULTS['tn']],
    ]
    cm_table = create_table_with_header(doc, cm_headers, cm_data)
    
    # Color code cells
    set_cell_background(cm_table.rows[1].cells[1], 'C8E6C9')  # TP - green
    set_cell_background(cm_table.rows[2].cells[2], 'C8E6C9')  # TN - green
    set_cell_background(cm_table.rows[1].cells[2], 'FFCDD2')  # FN - red
    set_cell_background(cm_table.rows[2].cells[1], 'FFCDD2')  # FP - red
    
    # Header column
    for i in range(1, 3):
        set_cell_background(cm_table.rows[i].cells[0], '1F4788')
        cm_table.rows[i].cells[0].paragraphs[0].runs[0].font.color.rgb = RGBColor(255, 255, 255)
        cm_table.rows[i].cells[0].paragraphs[0].runs[0].font.bold = True
    
    doc.add_paragraph()
    
    interp_p = doc.add_paragraph()
    interp_p.add_run('Interpretasi:\n').bold = True
    interp_p.add_run(f'• True Positives (TP) = {ACTUAL_RESULTS["tp"]}: ').bold = True
    interp_p.add_run('Prediksi benar perempuan sebagai perempuan\n')
    interp_p.add_run(f'• True Negatives (TN) = {ACTUAL_RESULTS["tn"]}: ').bold = True
    interp_p.add_run('Prediksi benar laki-laki sebagai laki-laki\n')
    interp_p.add_run(f'• False Positives (FP) = {ACTUAL_RESULTS["fp"]}: ').bold = True
    interp_p.add_run('Salah prediksi laki-laki sebagai perempuan\n')
    interp_p.add_run(f'• False Negatives (FN) = {ACTUAL_RESULTS["fn"]}: ').bold = True
    interp_p.add_run('Salah prediksi perempuan sebagai laki-laki\n\n')
    interp_p.add_run('Observasi Kunci: ').bold = True
    interp_p.add_run(f'Model berhasil mengidentifikasi {ACTUAL_RESULTS["tp"]} perempuan dengan benar dari total {ACTUAL_RESULTS["total_female"]} perempuan, dan {ACTUAL_RESULTS["tn"]} laki-laki dengan benar dari total {ACTUAL_RESULTS["total_male"]} laki-laki. Namun, masih terdapat {ACTUAL_RESULTS["fn"]} perempuan yang salah diprediksi sebagai laki-laki.')
    
    doc.add_page_break()
    
    # ========================================================================
    # 6. QUESTION 4 - ACCURACY
    # ========================================================================
    
    add_styled_heading(doc, '6. Question 4: Laporan Akurasi', level=1)
    
    q4_p = doc.add_paragraph()
    q4_p.add_run('Pertanyaan: ').bold = True
    q4_p.add_run('Gunakan fungsi confusionMatrix (atau ekuivalennya) untuk melaporkan akurasi.')
    
    # Accuracy table
    accuracy_headers = ['Metrik', 'Nilai', 'Formula']
    accuracy_data = [
        ['Overall Accuracy', f'{ACTUAL_RESULTS["accuracy"]:.2f}%', '(TP + TN) / Total'],
        ['Error Rate', f'{100 - ACTUAL_RESULTS["accuracy"]:.2f}%', '(FP + FN) / Total'],
    ]
    create_table_with_header(doc, accuracy_headers, accuracy_data)
    
    doc.add_paragraph()
    
    acc_interp = doc.add_paragraph()
    acc_interp.add_run('Interpretasi:\n').bold = True
    acc_interp.add_run(f'Model mencapai overall accuracy sebesar ')
    acc_interp.add_run(f'{ACTUAL_RESULTS["accuracy"]:.2f}%').bold = True
    acc_interp.add_run(', yang menunjukkan performa yang cukup baik untuk model sederhana berbasis majority class. Akurasi ini lebih baik daripada tebakan acak (50%) dan jauh lebih baik dari prevalence majority class ')
    acc_interp.add_run(f'({ACTUAL_RESULTS["prevalence_male"]:.2f}%).\n\n')
    acc_interp.add_run('Namun, penting untuk dicatat bahwa akurasi saja tidak cukup untuk mengevaluasi performa model, terutama ketika terdapat class imbalance. Kita perlu melihat metrik lain seperti sensitivity, specificity, dan F1-score untuk mendapatkan gambaran lengkap.')
    
    doc.add_page_break()
    
    # ========================================================================
    # 7. QUESTION 5 - SENSITIVITY & SPECIFICITY
    # ========================================================================
    
    add_styled_heading(doc, '7. Question 5: Sensitivity & Specificity', level=1)
    
    q5_p = doc.add_paragraph()
    q5_p.add_run('Pertanyaan: ').bold = True
    q5_p.add_run('Gunakan fungsi sensitivity dan specificity untuk melaporkan metrik ini.')
    
    q5_answer = doc.add_paragraph()
    q5_answer.add_run('Jawaban:\n').bold = True
    q5_answer.add_run('Sensitivity dan specificity memberikan wawasan tentang performa model untuk setiap kelas secara terpisah:')
    
    # Metrics table
    metrics_headers = ['Metrik', 'Nilai', 'Formula', 'Interpretasi']
    metrics_data = [
        ['Sensitivity (Recall)', f'{ACTUAL_RESULTS["sensitivity"]:.2f}%', 'TP/(TP+FN)', 'Deteksi perempuan'],
        ['Specificity', f'{ACTUAL_RESULTS["specificity"]:.2f}%', 'TN/(TN+FP)', 'Deteksi laki-laki'],
        ['Precision (PPV)', f'{ACTUAL_RESULTS["precision"]:.2f}%', 'TP/(TP+FP)', 'Akurasi prediksi Female'],
        ['F1-Score', f'{ACTUAL_RESULTS["f1_score"]:.2f}%', '2×P×R/(P+R)', 'Harmonic mean P & R'],
    ]
    create_table_with_header(doc, metrics_headers, metrics_data)
    
    add_styled_heading(doc, '7.1 Definisi Metrik', level=2)
    
    def_p = doc.add_paragraph()
    def_p.add_run('Sensitivity (True Positive Rate / Recall): ').bold = True
    def_p.add_run(f'Proporsi perempuan aktual yang teridentifikasi dengan benar sebagai perempuan. Nilai {ACTUAL_RESULTS["sensitivity"]:.2f}% menunjukkan model memiliki kemampuan terbatas dalam mendeteksi perempuan.\n\n')
    
    def_p.add_run('Specificity (True Negative Rate): ').bold = True
    def_p.add_run(f'Proporsi laki-laki aktual yang teridentifikasi dengan benar sebagai laki-laki. Nilai {ACTUAL_RESULTS["specificity"]:.2f}% menunjukkan model sangat baik dalam mengidentifikasi laki-laki.\n\n')
    
    def_p.add_run('Precision (Positive Predictive Value): ').bold = True
    def_p.add_run(f'Proporsi prediksi perempuan yang benar-benar perempuan. Nilai {ACTUAL_RESULTS["precision"]:.2f}% menunjukkan bahwa ketika model memprediksi perempuan, prediksi tersebut cukup akurat.\n\n')
    
    def_p.add_run('F1-Score: ').bold = True
    def_p.add_run(f'Harmonic mean dari precision dan recall yang memberikan ukuran seimbang. Nilai {ACTUAL_RESULTS["f1_score"]:.2f}% menunjukkan performa yang rendah ketika mempertimbangkan kedua metrik.')
    
    add_styled_heading(doc, '7.2 Analisis Kritis', level=2)
    
    crit_p = doc.add_paragraph()
    crit_p.add_run('Masalah yang Teridentifikasi:\n').bold = True
    crit_p.add_run(f'• Imbalanced Performance: Model menunjukkan specificity yang sangat tinggi ({ACTUAL_RESULTS["specificity"]:.2f}%) namun sensitivity yang rendah ({ACTUAL_RESULTS["sensitivity"]:.2f}%)\n')
    crit_p.add_run(f'• Class Imbalance Effect: Dataset memiliki lebih banyak laki-laki ({ACTUAL_RESULTS["prevalence_male"]:.2f}%) dibanding perempuan ({ACTUAL_RESULTS["prevalence_female"]:.2f}%)\n')
    crit_p.add_run('• Majority Class Bias: Model cenderung memprediksi class yang lebih prevalent (laki-laki untuk online)\n\n')
    
    crit_p.add_run('Akar Masalah:\n').bold = True
    crit_p.add_run(f'Aturan prediksi sederhana kita (majority class voting) bekerja dengan baik untuk mahasiswa in-class (memprediksi Female) karena {ACTUAL_RESULTS["inclass_prop_female"]:.1f}% adalah perempuan. Namun, untuk mahasiswa online yang jauh lebih banyak ({ACTUAL_RESULTS["online_count"]} dari {ACTUAL_RESULTS["total_obs"]}), model memprediksi Male karena {ACTUAL_RESULTS["online_prop_male"]:.1f}% adalah laki-laki.\n\n')
    
    crit_p.add_run('Implikasi:\n').bold = True
    crit_p.add_run('Ini mendemonstrasikan mengapa overall accuracy saja tidak cukup untuk mengevaluasi model klasifikasi, terutama dengan class imbalance. Kita perlu mempertimbangkan sensitivity, specificity, dan metrik seimbang seperti F1-score.')
    
    doc.add_page_break()
    
    # ========================================================================
    # 8. QUESTION 6 - PREVALENCE
    # ========================================================================
    
    add_styled_heading(doc, '8. Question 6: Prevalence', level=1)
    
    q6_p = doc.add_paragraph()
    q6_p.add_run('Pertanyaan: ').bold = True
    q6_p.add_run('Berapa prevalence (% perempuan) dalam dataset?')
    
    # Prevalence table
    prevalence_headers = ['Kategori', 'Jumlah', 'Persentase']
    prevalence_data = [
        ['Female', ACTUAL_RESULTS['total_female'], f'{ACTUAL_RESULTS["prevalence_female"]:.2f}%'],
        ['Male', ACTUAL_RESULTS['total_male'], f'{ACTUAL_RESULTS["prevalence_male"]:.2f}%'],
        ['Total', ACTUAL_RESULTS['total_obs'], '100.00%'],
    ]
    prev_table = create_table_with_header(doc, prevalence_headers, prevalence_data)
    # Highlight total row
    total_row = prev_table.rows[-1]
    for cell in total_row.cells:
        set_cell_background(cell, 'E8F0F7')
        cell.paragraphs[0].runs[0].font.bold = True
    
    doc.add_paragraph()
    
    prev_p = doc.add_paragraph()
    prev_p.add_run('Temuan Kunci: ').bold = True
    prev_p.add_run(f'Prevalence perempuan dalam dataset adalah ')
    prev_p.add_run(f'{ACTUAL_RESULTS["prevalence_female"]:.2f}%').bold = True
    prev_p.add_run(', sementara laki-laki mencakup ')
    prev_p.add_run(f'{ACTUAL_RESULTS["prevalence_male"]:.2f}%').bold = True
    prev_p.add_run('. Class imbalance ini merupakan faktor signifikan yang mempengaruhi performa model kita.\n\n')
    
    prev_p.add_run('Dampak pada Performa Model:\n').bold = True
    prev_p.add_run(f'• Distribusi yang tidak seimbang (rasio sekitar 3.4:1) menjelaskan mengapa strategi "prediksi majority class" naif menghasilkan akurasi {ACTUAL_RESULTS["accuracy"]:.2f}%\n')
    prev_p.add_run(f'• Perbedaan prevalence lebih mencolok pada grup in-class ({ACTUAL_RESULTS["inclass_prop_female"]:.1f}% perempuan) dibanding grup online ({ACTUAL_RESULTS["online_prop_female"]:.1f}% perempuan)\n')
    prev_p.add_run('• Overall prevalence sangat penting saat menginterpretasikan metrik precision dan sensitivity\n\n')
    
    prev_p.add_run('Prevalence dalam Konteks:\n').bold = True
    prev_p.add_run(f'Dalam machine learning, prevalence (juga disebut prior probability) sangat penting untuk memahami performa model. Model yang hanya memprediksi majority class akan mencapai akurasi sama dengan prevalence class tersebut. Dalam kasus kita, model yang memprediksi semua sebagai Male akan mencapai {ACTUAL_RESULTS["prevalence_male"]:.2f}% akurasi, namun model kita mencapai {ACTUAL_RESULTS["accuracy"]:.2f}% dengan memanfaatkan informasi dari variabel type.')
    
    doc.add_page_break()
    
    # ========================================================================
    # 9. VISUALISASI
    # ========================================================================
    
    add_styled_heading(doc, '9. Visualisasi Data', level=1)
    
    add_formatted_paragraph(doc, 'Visualisasi berikut memberikan wawasan grafis tentang dataset dan performa model:')
    
    doc.add_paragraph()
    
    # Check if visualization exists
    viz_path = "outputs/exercise_27_5_visualizations.png"
    if os.path.exists(viz_path):
        doc.add_picture(viz_path, width=Inches(6.5))
        
        caption = doc.add_paragraph()
        caption.add_run('Gambar 1: ').italic = True
        caption.add_run('Visualisasi komprehensif hasil Exercise 27.5. (Kiri-atas) Distribusi jenis kelamin berdasarkan type menunjukkan imbalance yang jelas, terutama pada grup in-class yang didominasi perempuan. (Kanan-atas) Heatmap confusion matrix mengungkapkan pattern prediksi model. (Kiri-bawah) Proporsi normalized menunjukkan distribusi gender yang berbeda antara mahasiswa in-class dan online. (Kanan-bawah) Perbandingan metrik performa menunjukkan specificity tinggi namun sensitivity rendah.').italic = True
        caption.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    else:
        note = doc.add_paragraph()
        note.add_run('Catatan: ').italic = True
        note.add_run('Visualisasi akan muncul setelah menjalankan script exercise_27_5.py').italic = True
    
    doc.add_page_break()
    
    # ========================================================================
    # 10. KESIMPULAN
    # ========================================================================
    
    add_styled_heading(doc, '10. Kesimpulan dan Pembelajaran Kunci', level=1)
    
    add_styled_heading(doc, '10.1 Ringkasan Temuan', level=2)
    
    summary_p = doc.add_paragraph()
    summary_p.add_run('Latihan ini mendemonstrasikan konsep fundamental dalam evaluasi machine learning melalui masalah klasifikasi biner. Temuan kunci meliputi:\n\n')
    
    summary_p.add_run('1. Hubungan Statistik: ').bold = True
    summary_p.add_run(f'Uji chi-square (χ² = {ACTUAL_RESULTS["chi2"]:.4f}, p = {ACTUAL_RESULTS["p_value"]:.4f}) mengkonfirmasi bahwa variabel type secara statistik bersifat prediktif terhadap sex.\n\n')
    
    summary_p.add_run('2. Performa Model: ').bold = True
    summary_p.add_run(f'Model prediksi majority-class sederhana kita mencapai akurasi {ACTUAL_RESULTS["accuracy"]:.2f}%, namun ini menutupi masalah performa spesifik class.\n\n')
    
    summary_p.add_run('3. Efek Class Imbalance: ').bold = True
    summary_p.add_run(f'Prevalence laki-laki {ACTUAL_RESULTS["prevalence_male"]:.2f}% menciptakan bias terhadap prediksi laki-laki, menghasilkan specificity sempurna ({ACTUAL_RESULTS["specificity"]:.2f}%) namun sensitivity rendah ({ACTUAL_RESULTS["sensitivity"]:.2f}%).\n\n')
    
    summary_p.add_run('4. Keterbatasan Metrik: ').bold = True
    summary_p.add_run('Overall accuracy saja bersifat menyesatkan—dapat tinggi bahkan ketika model gagal sepenuhnya memprediksi satu class.')
    
    add_styled_heading(doc, '10.2 Pembelajaran Kunci dari Chapter 27', level=2)
    
    learning_p = doc.add_paragraph()
    learning_p.add_run('1. Pentingnya Multiple Evaluation Metrics:\n').bold = True
    learning_p.add_run('Selalu periksa sensitivity, specificity, dan precision bersama overall accuracy. Model dapat memiliki akurasi tinggi namun tidak berguna untuk aplikasi praktis.\n\n')
    
    learning_p.add_run('2. Memahami Confusion Matrices:\n').bold = True
    learning_p.add_run('Confusion matrix memberikan gambaran lengkap performa model dengan menunjukkan semua empat kemungkinan outcome (TP, TN, FP, FN).\n\n')
    
    learning_p.add_run('3. Tantangan Class Imbalance:\n').bold = True
    learning_p.add_run('Ketika classes tidak seimbang, simple majority voting dapat mencapai akurasi yang wajar namun sepenuhnya mengabaikan minority class. Ini sangat problematik ketika minority class penting (misalnya, deteksi penyakit).\n\n')
    
    learning_p.add_run('4. Prevalence Matters:\n').bold = True
    learning_p.add_run('Prevalence setiap class mempengaruhi cara kita menginterpretasikan metrik seperti precision dan harus mempengaruhi pilihan metrik evaluasi kita.\n\n')
    
    learning_p.add_run('5. Kebutuhan Algorithm yang Lebih Baik:\n').bold = True
    learning_p.add_run('Latihan ini memotivasi kebutuhan akan algoritma machine learning yang lebih sophisticated yang dapat menangani class imbalance dan membuat prediksi lebih nuanced di luar simple majority voting.')
    
    add_styled_heading(doc, '10.3 Rekomendasi untuk Perbaikan', level=2)
    
    rec_p = doc.add_paragraph('Untuk meningkatkan performa model, kita bisa:\n\n')
    
    rec_p.add_run('1. Gunakan Algorithm yang Lebih Sophisticated: ').bold = True
    rec_p.add_run('Implementasikan logistic regression, decision trees, atau algoritma lain yang dapat belajar decision boundaries yang lebih kompleks.\n\n')
    
    rec_p.add_run('2. Tambahkan Lebih Banyak Features: ').bold = True
    rec_p.add_run('Inkorporasikan data height (seperti yang dimaksud awalnya) atau fitur relevan lain untuk meningkatkan daya prediktif.\n\n')
    
    rec_p.add_run('3. Tangani Class Imbalance: ').bold = True
    rec_p.add_run('Terapkan teknik seperti:\n')
    rec_p.add_run('   • Oversampling minority class (perempuan)\n')
    rec_p.add_run('   • Undersampling majority class (laki-laki)\n')
    rec_p.add_run('   • Menggunakan class weights dalam model\n')
    rec_p.add_run('   • Synthetic data generation (SMOTE)\n\n')
    
    rec_p.add_run('4. Optimasi untuk F1-Score: ').bold = True
    rec_p.add_run('Alih-alih memaksimalkan akurasi, optimasi untuk metrik yang menyeimbangkan precision dan recall.\n\n')
    
    rec_p.add_run('5. Set Appropriate Thresholds: ').bold = True
    rec_p.add_run('Untuk model probabilistik, sesuaikan prediction thresholds untuk mencapai trade-off sensitivity-specificity yang diinginkan.')
    
    doc.add_page_break()
    
    # ========================================================================
    # APPENDIX
    # ========================================================================
    
    add_styled_heading(doc, 'Appendix A: Kode Python Lengkap', level=1)
    
    app_p = doc.add_paragraph()
    app_p.add_run('Implementasi Python lengkap yang digunakan untuk menyelesaikan latihan ini tersedia dalam file script pendamping: ')
    app_p.add_run('exercise_27_5.py').bold = True
    app_p.add_run('\n\n')
    
    app_p.add_run('Library utama yang digunakan:\n').bold = True
    app_p.add_run('• pandas - Manipulasi dan analisis data\n')
    app_p.add_run('• numpy - Komputasi numerik\n')
    app_p.add_run('• scikit-learn - Metrik dan evaluasi machine learning\n')
    app_p.add_run('• matplotlib & seaborn - Visualisasi data\n')
    app_p.add_run('• scipy - Uji statistik (chi-square)\n\n')
    
    app_p.add_run('Kode mendemonstrasikan best practices dalam:\n').bold = True
    app_p.add_run('• Preprocessing data dan feature engineering\n')
    app_p.add_run('• Evaluasi model menggunakan multiple metrics\n')
    app_p.add_run('• Statistical hypothesis testing\n')
    app_p.add_run('• Visualisasi dan reporting profesional\n\n')
    
    app_p.add_run('Dataset:\n').bold = True
    app_p.add_run(f'Dataset aktual reported_heights.csv berisi {ACTUAL_RESULTS["total_obs"]} observasi dengan distribusi:\n')
    app_p.add_run(f'• In-class: {ACTUAL_RESULTS["inclass_count"]} mahasiswa\n')
    app_p.add_run(f'• Online: {ACTUAL_RESULTS["online_count"]} mahasiswa\n')
    app_p.add_run(f'• Female: {ACTUAL_RESULTS["total_female"]} ({ACTUAL_RESULTS["prevalence_female"]:.2f}%)\n')
    app_p.add_run(f'• Male: {ACTUAL_RESULTS["total_male"]} ({ACTUAL_RESULTS["prevalence_male"]:.2f}%)')
    
    doc.add_paragraph()
    
    add_styled_heading(doc, 'Referensi', level=1)
    
    ref_p = doc.add_paragraph()
    ref_p.add_run('1. Rafael A. Irizarry. (2023). ')
    ref_p.add_run('Introduction to Data Science: Data Analysis and Prediction Algorithms with R').italic = True
    ref_p.add_run('. Chapter 27: Introduction to Machine Learning. Available at: https://rafalab.dfci.harvard.edu/dsbook/\n\n')
    
    ref_p.add_run('2. James, G., Witten, D., Hastie, T., & Tibshirani, R. (2021). ')
    ref_p.add_run('An Introduction to Statistical Learning with Applications in R').italic = True
    ref_p.add_run('. 2nd Edition. Springer.\n\n')
    
    ref_p.add_run('3. Pedregosa, F., et al. (2011). Scikit-learn: Machine Learning in Python. ')
    ref_p.add_run('Journal of Machine Learning Research').italic = True
    ref_p.add_run(', 12, 2825-2830.\n\n')
    
    ref_p.add_run('4. Sokolova, M., & Lapalme, G. (2009). A systematic analysis of performance measures for classification tasks. ')
    ref_p.add_run('Information Processing & Management').italic = True
    ref_p.add_run(', 45(4), 427-437.\n\n')
    
    ref_p.add_run('5. Hastie, T., Tibshirani, R., & Friedman, J. (2009). ')
    ref_p.add_run('The Elements of Statistical Learning: Data Mining, Inference, and Prediction').italic = True
    ref_p.add_run('. 2nd Edition. Springer.')
    
    # Save document
    doc.save('Exercise_27_5_Updated_Results.docx')
    print("✅ Word document berhasil dibuat: Exercise_27_5_Updated_Results.docx")

if __name__ == "__main__":
    print("="*80)
    print("MEMBUAT WORD DOCUMENT DENGAN HASIL AKTUAL")
    print("="*80)
    print()
    
    create_word_report()
    
    print()
    print("="*80)
    print("SELESAI!")
    print("="*80)
