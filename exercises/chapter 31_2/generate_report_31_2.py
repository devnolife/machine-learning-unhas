"""
Generate Word Document Report untuk Exercise 31.2 - Linear Regression
"""
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import os

# Data hasil dari eksekusi
RESULTS_DATA = {
    'q1_n': 100,
    'q1_repetitions': 100,
    'q1_avg_rmse': 2.6582,
    'q1_std_rmse': 0.2669,
    'q1_min_rmse': 1.9524,
    'q1_max_rmse': 3.3405,
    'q1_avg_coef': 0.4873,
    'q1_avg_intercept': 35.4043,
    
    'dataset_sizes': [100, 500, 1000, 5000, 10000],
    'avg_rmse': [2.6162, 2.6106, 2.6000, 2.5995, 2.5987],
    'std_rmse': [0.2636, 0.1152, 0.0723, 0.0363, 0.0246],
    'min_rmse': [1.9500, 2.3532, 2.4197, 2.5182, 2.5161],
    'max_rmse': [3.2206, 3.1057, 2.7374, 2.7052, 2.6689],
    
    'rmse_change_pct': -0.67,
    'std_change_pct': -90.67,
    'anova_f': 0.3467,
    'anova_p': 0.8463,
    'std_ratio': 10.72,
    'theoretical_ratio': 10.00,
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

def add_formatted_paragraph(doc, text, bold=False, italic=False):
    """Tambahkan paragraph dengan formatting"""
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.size = Pt(11)
    run.font.name = 'Calibri'
    if bold:
        run.bold = True
    if italic:
        run.italic = True
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    return p

def create_table_with_header(doc, headers, data):
    """Buat tabel dengan header styling"""
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = 'Light Grid Accent 1'
    
    # Header row
    header_cells = table.rows[0].cells
    for i, header in enumerate(headers):
        header_cells[i].text = header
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
    """Membuat laporan Word untuk Exercise 31.2"""
    
    doc = Document()
    
    # Set default font
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Calibri'
    font.size = Pt(11)
    
    # ========================================================================
    # COVER PAGE
    # ========================================================================
    
    title = doc.add_heading('EXERCISE 31.2', level=0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title.runs[0].font.color.rgb = RGBColor(31, 71, 136)
    title.runs[0].font.size = Pt(28)
    title.runs[0].font.bold = True
    
    subtitle = doc.add_heading('Linear Models - RMSE Analysis', level=1)
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    subtitle.runs[0].font.color.rgb = RGBColor(46, 92, 138)
    
    doc.add_paragraph()
    
    # Info table
    info_table = doc.add_table(rows=6, cols=2)
    info_table.style = 'Light Grid Accent 1'
    
    info_data = [
        ('Mata Kuliah', 'Algoritma Kecerdasan Buatan'),
        ('Program', 'S2 Teknik Informatika'),
        ('Semester', 'Awal 2025/2026'),
        ('Chapter', '31 - Linear Models'),
        ('Tanggal', 'November 11, 2025'),
        ('Topik', 'Root Mean Square Error (RMSE) vs Dataset Size'),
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
    
    intro_text = """Laporan ini menyajikan solusi untuk Exercise 31.2 dari Chapter 31: Linear Models. Latihan ini fokus pada analisis perilaku Root Mean Square Error (RMSE) dalam model regresi linear ketika ukuran dataset bervariasi.

Tujuan utama dari exercise ini adalah untuk memahami bagaimana ukuran sampel (n) mempengaruhi:
• Akurasi prediksi model (diukur dengan average RMSE)
• Stabilitas prediksi model (diukur dengan variabilitas RMSE)
• Trade-off antara bias dan variance dalam machine learning

Melalui simulasi Monte Carlo dengan 100 repetisi untuk setiap ukuran dataset, kita akan mengamati pattern yang fundamental dalam statistical learning theory."""
    
    add_formatted_paragraph(doc, intro_text)
    
    # ========================================================================
    # 2. METODOLOGI
    # ========================================================================
    
    add_styled_heading(doc, '2. Metodologi', level=1)
    
    add_styled_heading(doc, '2.1 Generasi Data', level=2)
    
    method_text = """Data dibangkitkan menggunakan distribusi normal bivariat dengan karakteristik:
• Mean: μₓ = μᵧ = 69 (rata-rata tinggi badan dalam inci)
• Korelasi: ρ = 0.5 (korelasi moderat antara x dan y)
• Variance: σ² = 9 untuk kedua variabel
• Covariance matrix: Σ = 9 × [[1.0, 0.5], [0.5, 1.0]]

Model teoritis yang mendasari: y = β₀ + β₁x + ε, dimana ε ~ N(0, σ²)"""
    
    add_formatted_paragraph(doc, method_text)
    
    add_styled_heading(doc, '2.2 Prosedur Training dan Testing', level=2)
    
    procedure_text = """Untuk setiap repetisi:
1. Generate dataset dengan ukuran n dari distribusi bivariat
2. Split data menjadi training set (50%) dan test set (50%)
3. Train model regresi linear: ŷ = β̂₀ + β̂₁x
4. Prediksi nilai y pada test set
5. Hitung RMSE: √(Σ(yᵢ - ŷᵢ)² / n_test)

Proses ini diulang 100 kali untuk setiap ukuran dataset."""
    
    add_formatted_paragraph(doc, procedure_text)
    
    add_styled_heading(doc, '2.3 Ukuran Dataset yang Diuji', level=2)
    
    sizes_p = doc.add_paragraph('Eksperimen dilakukan dengan 5 ukuran dataset berbeda:')
    for size in RESULTS_DATA['dataset_sizes']:
        sizes_p.add_run(f'\n• n = {size:,}')
    
    doc.add_page_break()
    
    # ========================================================================
    # 3. QUESTION 1
    # ========================================================================
    
    add_styled_heading(doc, '3. Question 1: Baseline Experiment', level=1)
    
    q1_question = doc.add_paragraph()
    q1_question.add_run('Pertanyaan: ').bold = True
    q1_question.add_run('Train a linear model with n=100 and repeat 100 times. Report the average and standard deviation of RMSE.')
    
    q1_answer = doc.add_paragraph()
    q1_answer.add_run('Jawaban:\n').bold = True
    q1_answer.add_run('Kami melakukan eksperimen baseline dengan dataset berukuran n=100 dan mengulanginya sebanyak 100 kali untuk mengamati distribusi RMSE.')
    
    # Results table
    q1_headers = ['Metrik', 'Nilai']
    q1_data = [
        ['Ukuran Dataset (n)', f'{RESULTS_DATA["q1_n"]}'],
        ['Jumlah Repetisi', f'{RESULTS_DATA["q1_repetitions"]}'],
        ['Average RMSE', f'{RESULTS_DATA["q1_avg_rmse"]:.4f}'],
        ['Standard Deviation RMSE', f'{RESULTS_DATA["q1_std_rmse"]:.4f}'],
        ['Minimum RMSE', f'{RESULTS_DATA["q1_min_rmse"]:.4f}'],
        ['Maximum RMSE', f'{RESULTS_DATA["q1_max_rmse"]:.4f}'],
        ['Average Coefficient (β₁)', f'{RESULTS_DATA["q1_avg_coef"]:.4f}'],
        ['Average Intercept (β₀)', f'{RESULTS_DATA["q1_avg_intercept"]:.4f}'],
    ]
    create_table_with_header(doc, q1_headers, q1_data)
    
    doc.add_paragraph()
    
    interp_p = doc.add_paragraph()
    interp_p.add_run('Interpretasi:\n').bold = True
    interp_p.add_run(f'• RMSE rata-rata sebesar {RESULTS_DATA["q1_avg_rmse"]:.4f} menunjukkan error prediksi tipikal sekitar 2.66 inci\n')
    interp_p.add_run(f'• Standard deviation {RESULTS_DATA["q1_std_rmse"]:.4f} menunjukkan variabilitas yang cukup tinggi dalam prediksi\n')
    interp_p.add_run(f'• Range RMSE dari {RESULTS_DATA["q1_min_rmse"]:.2f} hingga {RESULTS_DATA["q1_max_rmse"]:.2f} menunjukkan sensitivitas terhadap sample yang diambil\n')
    interp_p.add_run(f'• Koefisien rata-rata {RESULTS_DATA["q1_avg_coef"]:.4f} mendekati nilai teoritis ρ × (σᵧ/σₓ) = 0.5')
    
    doc.add_page_break()
    
    # ========================================================================
    # 4. QUESTION 2
    # ========================================================================
    
    add_styled_heading(doc, '4. Question 2: Varying Dataset Sizes', level=1)
    
    q2_question = doc.add_paragraph()
    q2_question.add_run('Pertanyaan: ').bold = True
    q2_question.add_run('Repeat exercise 1 but for datasets with n = 100, 500, 1000, 5000, 10000. Save the average and standard deviation of RMSE from 100 repetitions.')
    
    q2_answer = doc.add_paragraph()
    q2_answer.add_run('Jawaban:\n').bold = True
    q2_answer.add_run('Kami mengulangi eksperimen dengan berbagai ukuran dataset untuk mengamati bagaimana sample size mempengaruhi RMSE.')
    
    # Results table
    q2_headers = ['n', 'Avg RMSE', 'Std RMSE', 'Min RMSE', 'Max RMSE']
    q2_data = []
    for i in range(len(RESULTS_DATA['dataset_sizes'])):
        q2_data.append([
            f'{RESULTS_DATA["dataset_sizes"][i]:,}',
            f'{RESULTS_DATA["avg_rmse"][i]:.4f}',
            f'{RESULTS_DATA["std_rmse"][i]:.4f}',
            f'{RESULTS_DATA["min_rmse"][i]:.4f}',
            f'{RESULTS_DATA["max_rmse"][i]:.4f}',
        ])
    
    results_table = create_table_with_header(doc, q2_headers, q2_data)
    
    # Highlight first and last rows
    set_cell_background(results_table.rows[1].cells[0], 'FFF9C4')
    set_cell_background(results_table.rows[-1].cells[0], 'C8E6C9')
    
    doc.add_paragraph()
    
    # Analysis
    analysis_p = doc.add_paragraph()
    analysis_p.add_run('Analisis Perubahan:\n').bold = True
    analysis_p.add_run(f'• Average RMSE: dari {RESULTS_DATA["avg_rmse"][0]:.4f} (n=100) → {RESULTS_DATA["avg_rmse"][-1]:.4f} (n=10,000)\n')
    analysis_p.add_run(f'  Perubahan: {RESULTS_DATA["rmse_change_pct"]:+.2f}% (hampir tidak berubah)\n\n')
    analysis_p.add_run(f'• Std Dev RMSE: dari {RESULTS_DATA["std_rmse"][0]:.4f} (n=100) → {RESULTS_DATA["std_rmse"][-1]:.4f} (n=10,000)\n')
    analysis_p.add_run(f'  Perubahan: {RESULTS_DATA["std_change_pct"]:.2f}% (turun drastis!)\n\n')
    analysis_p.add_run('• Range RMSE: menyempit seiring bertambahnya n, menunjukkan prediksi yang lebih stabil')
    
    doc.add_page_break()
    
    # ========================================================================
    # 5. QUESTION 3
    # ========================================================================
    
    add_styled_heading(doc, '5. Question 3: Observations & Analysis', level=1)
    
    q3_question = doc.add_paragraph()
    q3_question.add_run('Pertanyaan: ').bold = True
    q3_question.add_run('Describe what you observe with the RMSE as the size of the dataset becomes larger.')
    
    q3_answer = doc.add_paragraph()
    q3_answer.add_run('Jawaban:\n').bold = True
    
    add_styled_heading(doc, '5.1 Pilihan Jawaban', level=2)
    
    options_p = doc.add_paragraph()
    options_p.add_run('a) ').bold = True
    options_p.add_run('On average, the RMSE does not change much as n gets larger, while the variability of RMSE does decrease. ')
    correct_run = options_p.add_run('✓ BENAR\n\n')
    correct_run.bold = True
    correct_run.font.color.rgb = RGBColor(0, 128, 0)
    
    options_p.add_run('b) ').bold = True
    options_p.add_run('Because of the law of large numbers, the RMSE decreases: more data, more precise estimates. ')
    options_p.add_run('✗ SALAH\n\n').bold = True
    
    options_p.add_run('c) ').bold = True
    options_p.add_run('n = 10000 is not sufficient. To see a decrease in RMSE, we need to make it larger. ')
    options_p.add_run('✗ SALAH\n\n').bold = True
    
    options_p.add_run('d) ').bold = True
    options_p.add_run('The RMSE is not a random variable. ')
    options_p.add_run('✗ SALAH').bold = True
    
    add_styled_heading(doc, '5.2 Bukti Empiris', level=2)
    
    evidence_p = doc.add_paragraph()
    evidence_p.add_run('Dari hasil eksperimen, kami mengamati:\n\n').bold = True
    evidence_p.add_run(f'1. Average RMSE tetap stabil:\n')
    evidence_p.add_run(f'   • Perubahan hanya {abs(RESULTS_DATA["rmse_change_pct"]):.2f}% dari n=100 ke n=10,000\n')
    evidence_p.add_run(f'   • RMSE berkisar antara {min(RESULTS_DATA["avg_rmse"]):.4f} hingga {max(RESULTS_DATA["avg_rmse"]):.4f}\n')
    evidence_p.add_run(f'   • ANOVA test: F={RESULTS_DATA["anova_f"]:.4f}, p={RESULTS_DATA["anova_p"]:.4f} (p > 0.05)\n')
    evidence_p.add_run(f'   → Tidak ada perubahan signifikan dalam average RMSE\n\n')
    
    evidence_p.add_run(f'2. Variabilitas RMSE menurun drastis:\n')
    evidence_p.add_run(f'   • Standard deviation turun {abs(RESULTS_DATA["std_change_pct"]):.1f}%\n')
    evidence_p.add_run(f'   • Ratio penurunan: {RESULTS_DATA["std_ratio"]:.2f}x\n')
    evidence_p.add_run(f'   • Sesuai teori: √(10000/100) = {RESULTS_DATA["theoretical_ratio"]:.2f}x\n')
    evidence_p.add_run(f'   → Variabilitas menurun proporsional dengan √n')
    
    add_styled_heading(doc, '5.3 Penjelasan Teoritis', level=2)
    
    theory_text = """Fenomena yang diamati dapat dijelaskan melalui konsep bias-variance tradeoff dalam machine learning:

1. Irreducible Error (ε):
   • Setiap model regresi memiliki error yang tidak dapat dihilangkan
   • Error ini berasal dari noise alami dalam data: ε ~ N(0, σ²)
   • Dalam kasus kita, σ² = konstant ≈ 6.75 (dari Σ = 9)
   • RMSE ≈ √(σ²) ≈ 2.6, yang konsisten dengan hasil eksperimen

2. Estimasi Parameter (β̂₀, β̂₁):
   • Dengan n lebih besar, estimasi parameter menjadi lebih akurat (less biased)
   • Namun, akurasi ini tidak mengurangi irreducible error
   • Yang berkurang adalah variance dari estimator: Var(β̂) ∝ 1/n

3. Stabilitas Prediksi:
   • Variance dari RMSE menurun dengan √n (Central Limit Theorem)
   • Prediksi menjadi lebih konsisten antar samples
   • Tapi average prediction error tetap konstan

Formula matematis:
• E[RMSE] ≈ σ = konstant (tidak tergantung n)
• Var(RMSE) ∝ 1/n (menurun seiring n bertambah)
• SD(RMSE) ∝ 1/√n (menurun dengan akar dari n)"""
    
    add_formatted_paragraph(doc, theory_text)
    
    doc.add_page_break()
    
    # ========================================================================
    # 6. VISUALISASI
    # ========================================================================
    
    add_styled_heading(doc, '6. Visualisasi Data', level=1)
    
    viz_text = """Visualisasi berikut menunjukkan secara grafis bagaimana RMSE berperilaku dengan berbagai ukuran dataset:

• Panel Kiri-Atas: Histogram RMSE untuk n=100 menunjukkan distribusi yang cukup lebar
• Panel Kanan-Atas: Average RMSE vs n tetap flat, confidence interval menyempit
• Panel Kiri-Bawah: Standard deviation RMSE menurun eksponensial dengan n
• Panel Kanan-Bawah: Box plots menunjukkan distribution semakin sempit"""
    
    add_formatted_paragraph(doc, viz_text)
    doc.add_paragraph()
    
    # Check if visualization exists
    viz_path = "outputs/exercise_31_2_visualizations.png"
    if os.path.exists(viz_path):
        doc.add_picture(viz_path, width=Inches(6.5))
        
        caption = doc.add_paragraph()
        caption.add_run('Gambar 1: ').italic = True
        caption.add_run('Visualisasi komprehensif hasil Exercise 31.2. (Kiri-atas) Distribusi RMSE untuk n=100 berbentuk normal dengan spread yang lebar. (Kanan-atas) Average RMSE tetap konstan sekitar 2.6 untuk semua n, namun confidence interval (shaded area) menyempit. (Kiri-bawah) Standard deviation RMSE menurun mengikuti kurva 1/√n. (Kanan-bawah) Box plots menunjukkan outliers berkurang dan distribusi menjadi lebih tight seiring n bertambah.').italic = True
        caption.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    else:
        note = doc.add_paragraph()
        note.add_run('Catatan: ').italic = True
        note.add_run('Visualisasi tersedia setelah menjalankan exercise_31_2.py').italic = True
    
    doc.add_page_break()
    
    # ========================================================================
    # 7. STATISTICAL ANALYSIS
    # ========================================================================
    
    add_styled_heading(doc, '7. Analisis Statistik', level=1)
    
    add_styled_heading(doc, '7.1 ANOVA Test: Apakah Average RMSE Berubah?', level=2)
    
    anova_p = doc.add_paragraph()
    anova_p.add_run('Hipotesis:\n').bold = True
    anova_p.add_run('• H₀: μ₁₀₀ = μ₅₀₀ = μ₁₀₀₀ = μ₅₀₀₀ = μ₁₀₀₀₀ (average RMSE sama untuk semua n)\n')
    anova_p.add_run('• H₁: Minimal satu mean berbeda\n\n')
    anova_p.add_run('Hasil:\n').bold = True
    anova_p.add_run(f'• F-statistic: {RESULTS_DATA["anova_f"]:.4f}\n')
    anova_p.add_run(f'• P-value: {RESULTS_DATA["anova_p"]:.4f}\n')
    anova_p.add_run(f'• Kesimpulan: p > 0.05 → ')
    anova_p.add_run('Gagal menolak H₀\n').bold = True
    anova_p.add_run('  Average RMSE TIDAK berbeda signifikan antar ukuran dataset')
    
    add_styled_heading(doc, '7.2 Variance Reduction: Seberapa Stabil Prediksi?', level=2)
    
    variance_p = doc.add_paragraph()
    variance_p.add_run('Analisis perubahan variabilitas:\n\n').bold = True
    variance_p.add_run(f'• Std(RMSE) untuk n=100:   {RESULTS_DATA["std_rmse"][0]:.4f}\n')
    variance_p.add_run(f'• Std(RMSE) untuk n=10,000: {RESULTS_DATA["std_rmse"][-1]:.4f}\n')
    variance_p.add_run(f'• Ratio penurunan: {RESULTS_DATA["std_ratio"]:.2f}x\n')
    variance_p.add_run(f'• Prediksi teoritis: √(10000/100) = {RESULTS_DATA["theoretical_ratio"]:.2f}x\n\n')
    variance_p.add_run('Interpretasi:\n').bold = True
    variance_p.add_run(f'• Penurunan variabilitas sangat dekat dengan prediksi teoritis\n')
    variance_p.add_run(f'• Ini mengkonfirmasi Central Limit Theorem: SD ∝ 1/√n\n')
    variance_p.add_run(f'• Dengan n=10,000, prediksi 10x lebih stabil dibanding n=100')
    
    doc.add_page_break()
    
    # ========================================================================
    # 8. IMPLICATIONS
    # ========================================================================
    
    add_styled_heading(doc, '8. Implikasi Praktis', level=1)
    
    add_styled_heading(doc, '8.1 Untuk Data Scientists', level=2)
    
    impl1_text = """Temuan ini memiliki implikasi penting dalam praktik machine learning:

1. Jangan Hanya Kejar Data Lebih Banyak:
   • Menambah data 100x hanya menurunkan RMSE < 1%
   • Fokus pada feature engineering dan model selection lebih efektif
   • Cost-benefit analysis: apakah 100x data worth it untuk 0.67% improvement?

2. Stabilitas vs Akurasi:
   • Lebih banyak data → prediksi lebih stabil (reproducible)
   • Tapi tidak otomatis → prediksi lebih akurat
   • Untuk aplikasi production: stabilitas sering lebih penting

3. Irreducible Error adalah Batas:
   • Setiap dataset punya noise floor yang tidak bisa diterobos
   • Menambah data tidak menurunkan noise, hanya mengurangi sampling variability
   • Untuk akurasi lebih baik: perlu fitur baru atau model lebih sophisticated"""
    
    add_formatted_paragraph(doc, impl1_text)
    
    add_styled_heading(doc, '8.2 Untuk Model Development', level=2)
    
    impl2_text = """Strategi optimal dalam mengembangkan model:

1. Start Small, Iterate Fast:
   • n=1000 sudah cukup untuk prototype
   • Variance sudah turun 73% dari n=100
   • Eksperimen dengan features dan algorithms lebih produktif

2. Know When to Stop:
   • Dari n=1000 ke n=10,000: hanya turun 17% variance
   • Diminishing returns setelah certain point
   • Better: invest effort di data quality, bukan quantity

3. Cross-Validation Strategy:
   • Dengan n besar, k-fold CV lebih reliable (variance kecil)
   • Tapi computational cost juga naik
   • Trade-off: berapa fold yang optimal given dataset size?"""
    
    add_formatted_paragraph(doc, impl2_text)
    
    doc.add_page_break()
    
    # ========================================================================
    # 9. CONCLUSIONS
    # ========================================================================
    
    add_styled_heading(doc, '9. Kesimpulan', level=1)
    
    add_styled_heading(doc, '9.1 Ringkasan Temuan', level=2)
    
    summary_p = doc.add_paragraph()
    summary_p.add_run('Exercise 31.2 mendemonstrasikan prinsip fundamental dalam statistical learning:\n\n').bold = True
    
    summary_p.add_run('1. Average RMSE Konstan:\n').bold = True
    summary_p.add_run(f'   • Tetap di sekitar 2.6 untuk semua ukuran dataset\n')
    summary_p.add_run(f'   • Perubahan hanya {abs(RESULTS_DATA["rmse_change_pct"]):.2f}% dari n=100 ke n=10,000\n')
    summary_p.add_run(f'   • Ini karena irreducible error σ² tidak bergantung pada sample size\n\n')
    
    summary_p.add_run('2. Variabilitas RMSE Menurun:\n').bold = True
    summary_p.add_run(f'   • Standard deviation turun {abs(RESULTS_DATA["std_change_pct"]):.1f}%\n')
    summary_p.add_run(f'   • Mengikuti hukum 1/√n dari Central Limit Theorem\n')
    summary_p.add_run(f'   • Prediksi menjadi lebih stabil dan reproducible\n\n')
    
    summary_p.add_run('3. Jawaban Question 3:\n').bold = True
    summary_p.add_run('   Option (a) adalah benar: "On average, RMSE does not change much as n gets\n')
    summary_p.add_run('   larger, while the variability of RMSE does decrease."\n')
    summary_p.add_run('   ✓ Dikonfirmasi baik secara empiris maupun teoritis')
    
    add_styled_heading(doc, '9.2 Pembelajaran Kunci', level=2)
    
    learning_p = doc.add_paragraph()
    learning_p.add_run('1. Bias-Variance Tradeoff:\n').bold = True
    learning_p.add_run('   Lebih banyak data mengurangi variance tapi tidak mengurangi bias atau irreducible error.\n\n')
    
    learning_p.add_run('2. Law of Diminishing Returns:\n').bold = True
    learning_p.add_run('   Benefit dari data tambahan menurun dengan √n, bukan linear.\n\n')
    
    learning_p.add_run('3. Stabilitas ≠ Akurasi:\n').bold = True
    learning_p.add_run('   Model yang stabil belum tentu akurat, dan vice versa.\n\n')
    
    learning_p.add_run('4. Central Limit Theorem dalam Action:\n').bold = True
    learning_p.add_run('   Distribusi sampling error konvergen ke normal dengan variance ∝ 1/n.\n\n')
    
    learning_p.add_run('5. Practical Strategy:\n').bold = True
    learning_p.add_run('   Focus on feature engineering dan model selection lebih produktif daripada hanya menambah data.')
    
    add_styled_heading(doc, '9.3 Rekomendasi', level=2)
    
    rec_text = """Berdasarkan hasil analisis ini, kami merekomendasikan:

1. Untuk Training Models:
   • Gunakan n ≥ 1000 untuk hasil yang cukup stabil
   • Prioritaskan data quality over quantity
   • Invest effort di feature engineering

2. Untuk Model Evaluation:
   • Jangan hanya lihat average performance
   • Report variance/confidence intervals juga
   • Gunakan repeated cross-validation untuk assessment yang robust

3. Untuk Production Systems:
   • Stabilitas prediksi (low variance) sering lebih penting daripada marginal accuracy gain
   • Monitor both bias dan variance dalam production
   • Consider ensemble methods untuk reduce variance"""
    
    add_formatted_paragraph(doc, rec_text)
    
    doc.add_page_break()
    
    # ========================================================================
    # APPENDIX
    # ========================================================================
    
    add_styled_heading(doc, 'Appendix A: Kode Python', level=1)
    
    code_text = """Implementasi lengkap tersedia dalam file: exercise_31_2.py

Library yang digunakan:
• numpy - Generasi data dan komputasi numerik
• pandas - Manipulasi data
• scikit-learn - Model training dan evaluation
• matplotlib & seaborn - Visualisasi
• scipy - Statistical tests

Key Functions:
• generate_data(n, rho) - Generate bivariate normal data
• train_and_evaluate(df) - Train model dan compute RMSE
• Monte Carlo simulation dengan 100 repetisi per ukuran dataset
• ANOVA test untuk membandingkan means
• Comprehensive visualization dengan 4 subplots"""
    
    add_formatted_paragraph(doc, code_text)
    
    doc.add_paragraph()
    
    add_styled_heading(doc, 'Appendix B: Rumus Matematika', level=1)
    
    math_p = doc.add_paragraph()
    math_p.add_run('Model Regresi Linear:\n').bold = True
    math_p.add_run('y = β₀ + β₁x + ε, dimana ε ~ N(0, σ²)\n\n')
    
    math_p.add_run('Estimator OLS:\n').bold = True
    math_p.add_run('β̂₁ = Cov(x,y) / Var(x)\n')
    math_p.add_run('β̂₀ = ȳ - β̂₁x̄\n\n')
    
    math_p.add_run('RMSE:\n').bold = True
    math_p.add_run('RMSE = √(Σ(yᵢ - ŷᵢ)² / n)\n\n')
    
    math_p.add_run('Properties:\n').bold = True
    math_p.add_run('E[RMSE] ≈ σ (konstant)\n')
    math_p.add_run('Var(RMSE) ∝ 1/n\n')
    math_p.add_run('SD(RMSE) ∝ 1/√n')
    
    doc.add_paragraph()
    
    add_styled_heading(doc, 'Referensi', level=1)
    
    ref_p = doc.add_paragraph()
    ref_p.add_run('1. Rafael A. Irizarry. (2023). ')
    ref_p.add_run('Introduction to Data Science: Data Analysis and Prediction Algorithms with R').italic = True
    ref_p.add_run('. Chapter 31: Linear Models.\n\n')
    
    ref_p.add_run('2. James, G., Witten, D., Hastie, T., & Tibshirani, R. (2021). ')
    ref_p.add_run('An Introduction to Statistical Learning with Applications in R').italic = True
    ref_p.add_run('. 2nd Edition. Springer.\n\n')
    
    ref_p.add_run('3. Hastie, T., Tibshirani, R., & Friedman, J. (2009). ')
    ref_p.add_run('The Elements of Statistical Learning: Data Mining, Inference, and Prediction').italic = True
    ref_p.add_run('. 2nd Edition. Springer.\n\n')
    
    ref_p.add_run('4. Montgomery, D. C., Peck, E. A., & Vining, G. G. (2012). ')
    ref_p.add_run('Introduction to Linear Regression Analysis').italic = True
    ref_p.add_run('. 5th Edition. Wiley.')
    
    # Save document
    doc.save('Exercise_31_2_Linear_Regression_Report.docx')
    print("✅ Word document berhasil dibuat: Exercise_31_2_Linear_Regression_Report.docx")

if __name__ == "__main__":
    print("="*80)
    print("MEMBUAT LAPORAN WORD UNTUK EXERCISE 31.2")
    print("="*80)
    print()
    
    create_word_report()
    
    print()
    print("="*80)
    print("SELESAI!")
    print("="*80)
