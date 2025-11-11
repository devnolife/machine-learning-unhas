"""
Generate Professional Word Report for Exercise 31.4
Logistic Regression - Comparing Linear vs Logistic Regression
"""

import os
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import pandas as pd
from datetime import datetime

def set_cell_border(cell, **kwargs):
    """
    Set cell border for table cells
    """
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    
    for edge in ('top', 'left', 'bottom', 'right'):
        edge_data = kwargs.get(edge)
        if edge_data:
            tag = 'w:{}'.format(edge)
            element = tcPr.find(qn(tag))
            if element is None:
                element = OxmlElement(tag)
                tcPr.append(element)
            for key, value in edge_data.items():
                element.set(qn('w:{}'.format(key)), str(value))

def add_styled_paragraph(doc, text, style='Normal', bold=False, size=None, color=None, align=None):
    """Add paragraph with custom styling"""
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = bold
    if size:
        run.font.size = Pt(size)
    if color:
        run.font.color.rgb = RGBColor(*color)
    if align:
        p.alignment = align
    return p

def create_header(doc):
    """Create document header"""
    # Title
    title = doc.add_heading('LAPORAN PRAKTIKUM', level=1)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    # Exercise info
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run('Exercise 31.4 No. 1')
    run.bold = True
    run.font.size = Pt(14)
    
    # Topic
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run('Logistic Regression: Perbandingan Linear Regression vs Logistic Regression')
    run.font.size = Pt(12)
    run.italic = True
    
    doc.add_paragraph()  # Spacing
    
    # Student info table
    table = doc.add_table(rows=5, cols=2)
    table.style = 'Light Grid Accent 1'
    
    info = [
        ('Nama', 'Devnolife'),
        ('Program Studi', 'S2 Teknik Informatika'),
        ('Universitas', 'Universitas Hasanuddin'),
        ('Tanggal', datetime.now().strftime('%d %B %Y')),
        ('Buku Referensi', 'Introduction to Data Science by Rafael A. Irizarry')
    ]
    
    for i, (label, value) in enumerate(info):
        table.rows[i].cells[0].text = label
        table.rows[i].cells[1].text = value
        
        # Bold label
        for run in table.rows[i].cells[0].paragraphs[0].runs:
            run.bold = True
    
    doc.add_page_break()

def add_section_1_introduction(doc):
    """Section 1: Introduction"""
    doc.add_heading('1. PENDAHULUAN', level=1)
    
    doc.add_heading('1.1 Latar Belakang', level=2)
    text = """Exercise 31.4 no. 1 dari buku Introduction to Data Science membahas perbandingan antara Linear 
Regression dan Logistic Regression untuk masalah klasifikasi biner. Meskipun Logistic Regression adalah 
metode standar untuk klasifikasi, Linear Regression juga dapat digunakan dengan threshold 0.5 untuk 
mengklasifikasikan data. Exercise ini bertujuan untuk membandingkan akurasi kedua metode tersebut."""
    doc.add_paragraph(text)
    
    doc.add_heading('1.2 Tujuan', level=2)
    doc.add_paragraph('Tujuan dari exercise ini adalah:')
    doc.add_paragraph('1. Membangkitkan dataset klasifikasi biner menggunakan fungsi make_data()', style='List Number')
    doc.add_paragraph('2. Melatih model Linear Regression untuk klasifikasi dengan threshold 0.5', style='List Number')
    doc.add_paragraph('3. Melatih model Logistic Regression untuk klasifikasi', style='List Number')
    doc.add_paragraph('4. Membandingkan akurasi kedua model pada test set', style='List Number')
    doc.add_paragraph('5. Menganalisis perbedaan karakteristik prediksi kedua model', style='List Number')
    
    doc.add_heading('1.3 Pertanyaan Research', level=2)
    p = doc.add_paragraph()
    run = p.add_run('Apakah Linear Regression dan Logistic Regression memberikan akurasi yang sama ketika digunakan untuk masalah klasifikasi biner?')
    run.italic = True
    run.font.color.rgb = RGBColor(0, 51, 102)
    
    doc.add_page_break()

def add_section_2_methodology(doc):
    """Section 2: Methodology"""
    doc.add_heading('2. METODOLOGI', level=1)
    
    doc.add_heading('2.1 Dataset', level=2)
    doc.add_paragraph('Dataset dibangkitkan menggunakan fungsi make_data() dengan karakteristik:')
    
    # Dataset characteristics table
    table = doc.add_table(rows=6, cols=2)
    table.style = 'Light Grid Accent 1'
    
    data_info = [
        ('Jumlah Sampel (n)', '1,000'),
        ('Proporsi Kelas (p)', '0.5 (balanced)'),
        ('Distribusi Kelas 0', 'Normal(μ=0, σ=1)'),
        ('Distribusi Kelas 1', 'Normal(μ=2, σ=1)'),
        ('Training Set', '500 sampel'),
        ('Test Set', '500 sampel')
    ]
    
    for i, (label, value) in enumerate(data_info):
        table.rows[i].cells[0].text = label
        table.rows[i].cells[1].text = value
        for run in table.rows[i].cells[0].paragraphs[0].runs:
            run.bold = True
    
    doc.add_paragraph()
    
    doc.add_heading('2.2 Model Linear Regression', level=2)
    text = """Linear Regression memodelkan hubungan linear antara predictor X dan target Y:
    
    ŷ = β₀ + β₁x
    
Untuk klasifikasi, prediksi dikonversi menjadi kelas menggunakan threshold 0.5:
    - Jika ŷ ≥ 0.5 → Kelas 1
    - Jika ŷ < 0.5 → Kelas 0
    
Model diestimasi menggunakan Ordinary Least Squares (OLS) yang meminimalkan:
    
    Σ(yᵢ - ŷᵢ)²"""
    doc.add_paragraph(text)
    
    doc.add_heading('2.3 Model Logistic Regression', level=2)
    text = """Logistic Regression memodelkan probabilitas kelas menggunakan fungsi sigmoid:
    
    P(Y=1|X=x) = 1 / (1 + e^(-β₀ - β₁x))
    
Fungsi sigmoid memastikan output selalu berada dalam rentang [0, 1]. Klasifikasi dilakukan dengan:
    - Jika P(Y=1|X) ≥ 0.5 → Kelas 1
    - Jika P(Y=1|X) < 0.5 → Kelas 0
    
Model diestimasi menggunakan Maximum Likelihood Estimation yang meminimalkan log-loss (cross-entropy):
    
    -Σ[yᵢ log(p̂ᵢ) + (1-yᵢ) log(1-p̂ᵢ)]"""
    doc.add_paragraph(text)
    
    doc.add_heading('2.4 Metrik Evaluasi', level=2)
    doc.add_paragraph('Model dievaluasi menggunakan metrik berikut:')
    
    metrics = [
        ('Accuracy', 'Proporsi prediksi yang benar: (TP + TN) / (TP + TN + FP + FN)'),
        ('Precision', 'Proporsi prediksi positif yang benar: TP / (TP + FP)'),
        ('Recall (Sensitivity)', 'Proporsi actual positif yang terdeteksi: TP / (TP + FN)'),
        ('F1-Score', 'Harmonic mean dari precision dan recall: 2 × (Precision × Recall) / (Precision + Recall)'),
        ('Confusion Matrix', 'Tabel kontingensi actual vs predicted classes')
    ]
    
    for metric, desc in metrics:
        p = doc.add_paragraph(style='List Bullet')
        p.add_run(f'{metric}: ').bold = True
        p.add_run(desc)
    
    doc.add_page_break()

def add_section_3_results(doc):
    """Section 3: Results"""
    doc.add_heading('3. HASIL ANALISIS', level=1)
    
    doc.add_heading('3.1 Distribusi Data', level=2)
    doc.add_paragraph('Distribusi kelas dalam training set:')
    
    # Class distribution table
    table = doc.add_table(rows=3, cols=2)
    table.style = 'Light Grid Accent 1'
    
    table.rows[0].cells[0].text = 'Kelas'
    table.rows[0].cells[1].text = 'Jumlah Sampel'
    for run in table.rows[0].cells[0].paragraphs[0].runs:
        run.bold = True
    for run in table.rows[0].cells[1].paragraphs[0].runs:
        run.bold = True
    
    table.rows[1].cells[0].text = 'Kelas 0'
    table.rows[1].cells[1].text = '251 (50.2%)'
    table.rows[2].cells[0].text = 'Kelas 1'
    table.rows[2].cells[1].text = '249 (49.8%)'
    
    doc.add_paragraph()
    
    # Add visualization
    img_path = 'chapter_31_4/outputs/data_distribution.png'
    if os.path.exists(img_path):
        doc.add_paragraph('Gambar 1. Distribusi Data Training Set', style='Caption')
        doc.add_picture(img_path, width=Inches(5.5))
        last_paragraph = doc.paragraphs[-1]
        last_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_paragraph()
    text = """Dataset menunjukkan distribusi kelas yang seimbang dengan overlap moderat antara kedua kelas. 
Kelas 0 terpusat di x=0 dan Kelas 1 terpusat di x=2, dengan standar deviasi 1 untuk kedua kelas."""
    doc.add_paragraph(text)
    
    doc.add_page_break()
    
    doc.add_heading('3.2 Hasil Linear Regression', level=2)
    
    doc.add_paragraph('Parameter model yang diestimasi:')
    
    # Linear regression parameters
    table = doc.add_table(rows=3, cols=2)
    table.style = 'Light Grid Accent 1'
    
    table.rows[0].cells[0].text = 'Parameter'
    table.rows[0].cells[1].text = 'Nilai'
    for run in table.rows[0].cells[0].paragraphs[0].runs:
        run.bold = True
    for run in table.rows[0].cells[1].paragraphs[0].runs:
        run.bold = True
    
    table.rows[1].cells[0].text = 'Coefficient (β₁)'
    table.rows[1].cells[1].text = '0.2625'
    table.rows[2].cells[0].text = 'Intercept (β₀)'
    table.rows[2].cells[1].text = '0.2160'
    
    doc.add_paragraph()
    
    doc.add_paragraph('Performa model pada test set:')
    
    # Performance metrics
    table = doc.add_table(rows=5, cols=3)
    table.style = 'Light Grid Accent 1'
    
    # Header
    table.rows[0].cells[0].text = 'Metrik'
    table.rows[0].cells[1].text = 'Kelas 0'
    table.rows[0].cells[2].text = 'Kelas 1'
    for i in range(3):
        for run in table.rows[0].cells[i].paragraphs[0].runs:
            run.bold = True
        table.rows[0].cells[i].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    metrics_data = [
        ('Precision', '0.8548 (85.48%)', '0.8224 (82.24%)'),
        ('Recall', '0.8175 (81.75%)', '0.8589 (85.89%)'),
        ('F1-Score', '0.8357 (83.57%)', '0.8402 (84.02%)'),
        ('Accuracy', '0.8380 (83.80%)', '0.8380 (83.80%)')
    ]
    
    for i, (metric, class0, class1) in enumerate(metrics_data, 1):
        table.rows[i].cells[0].text = metric
        table.rows[i].cells[1].text = class0
        table.rows[i].cells[2].text = class1
        for run in table.rows[i].cells[0].paragraphs[0].runs:
            run.bold = True
    
    doc.add_paragraph()
    
    doc.add_paragraph('Confusion Matrix:')
    
    # Confusion matrix
    table = doc.add_table(rows=3, cols=3)
    table.style = 'Light Grid Accent 1'
    
    table.rows[0].cells[0].text = ''
    table.rows[0].cells[1].text = 'Predicted 0'
    table.rows[0].cells[2].text = 'Predicted 1'
    table.rows[1].cells[0].text = 'Actual 0'
    table.rows[2].cells[0].text = 'Actual 1'
    
    for i in range(3):
        for j in range(3):
            if i == 0 or j == 0:
                for run in table.rows[i].cells[j].paragraphs[0].runs:
                    run.bold = True
                table.rows[i].cells[j].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    table.rows[1].cells[1].text = '206 (TN)'
    table.rows[1].cells[2].text = '46 (FP)'
    table.rows[2].cells[1].text = '35 (FN)'
    table.rows[2].cells[2].text = '213 (TP)'
    
    for i in range(1, 3):
        for j in range(1, 3):
            table.rows[i].cells[j].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_paragraph()
    
    # Highlight box for prediction range
    p = doc.add_paragraph()
    run = p.add_run('⚠️ Catatan Penting tentang Prediksi Linear Regression:')
    run.bold = True
    run.font.color.rgb = RGBColor(255, 0, 0)
    
    doc.add_paragraph('• Range prediksi: -0.4402 hingga 1.2924')
    doc.add_paragraph('• Prediksi < 0: 45 sampel (9.0%)')
    doc.add_paragraph('• Prediksi > 1: 39 sampel (7.8%)')
    doc.add_paragraph('• Total prediksi di luar [0,1]: 84 sampel (16.8%)')
    
    p = doc.add_paragraph()
    run = p.add_run('Linear Regression menghasilkan prediksi di luar rentang [0,1], yang tidak dapat diinterpretasikan sebagai probabilitas yang valid.')
    run.italic = True
    
    doc.add_page_break()
    
    doc.add_heading('3.3 Hasil Logistic Regression', level=2)
    
    doc.add_paragraph('Parameter model yang diestimasi:')
    
    # Logistic regression parameters
    table = doc.add_table(rows=3, cols=2)
    table.style = 'Light Grid Accent 1'
    
    table.rows[0].cells[0].text = 'Parameter'
    table.rows[0].cells[1].text = 'Nilai'
    for run in table.rows[0].cells[0].paragraphs[0].runs:
        run.bold = True
    for run in table.rows[0].cells[1].paragraphs[0].runs:
        run.bold = True
    
    table.rows[1].cells[0].text = 'Coefficient (β₁)'
    table.rows[1].cells[1].text = '2.0105'
    table.rows[2].cells[0].text = 'Intercept (β₀)'
    table.rows[2].cells[1].text = '-2.1641'
    
    doc.add_paragraph()
    
    doc.add_paragraph('Performa model pada test set:')
    
    # Performance metrics
    table = doc.add_table(rows=5, cols=3)
    table.style = 'Light Grid Accent 1'
    
    # Header
    table.rows[0].cells[0].text = 'Metrik'
    table.rows[0].cells[1].text = 'Kelas 0'
    table.rows[0].cells[2].text = 'Kelas 1'
    for i in range(3):
        for run in table.rows[0].cells[i].paragraphs[0].runs:
            run.bold = True
        table.rows[0].cells[i].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    metrics_data = [
        ('Precision', '0.8536 (85.36%)', '0.8161 (81.61%)'),
        ('Recall', '0.8095 (80.95%)', '0.8589 (85.89%)'),
        ('F1-Score', '0.8310 (83.10%)', '0.8369 (83.69%)'),
        ('Accuracy', '0.8340 (83.40%)', '0.8340 (83.40%)')
    ]
    
    for i, (metric, class0, class1) in enumerate(metrics_data, 1):
        table.rows[i].cells[0].text = metric
        table.rows[i].cells[1].text = class0
        table.rows[i].cells[2].text = class1
        for run in table.rows[i].cells[0].paragraphs[0].runs:
            run.bold = True
    
    doc.add_paragraph()
    
    doc.add_paragraph('Confusion Matrix:')
    
    # Confusion matrix
    table = doc.add_table(rows=3, cols=3)
    table.style = 'Light Grid Accent 1'
    
    table.rows[0].cells[0].text = ''
    table.rows[0].cells[1].text = 'Predicted 0'
    table.rows[0].cells[2].text = 'Predicted 1'
    table.rows[1].cells[0].text = 'Actual 0'
    table.rows[2].cells[0].text = 'Actual 1'
    
    for i in range(3):
        for j in range(3):
            if i == 0 or j == 0:
                for run in table.rows[i].cells[j].paragraphs[0].runs:
                    run.bold = True
                table.rows[i].cells[j].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    table.rows[1].cells[1].text = '204 (TN)'
    table.rows[1].cells[2].text = '48 (FP)'
    table.rows[2].cells[1].text = '35 (FN)'
    table.rows[2].cells[2].text = '213 (TP)'
    
    for i in range(1, 3):
        for j in range(1, 3):
            table.rows[i].cells[j].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_paragraph()
    
    # Highlight box for probability range
    p = doc.add_paragraph()
    run = p.add_run('✓ Keunggulan Logistic Regression:')
    run.bold = True
    run.font.color.rgb = RGBColor(0, 128, 0)
    
    doc.add_paragraph('• Range probabilitas: 0.0008 hingga 0.9977')
    doc.add_paragraph('• Semua prediksi dalam rentang [0,1] yang valid')
    doc.add_paragraph('• Mean probability: 0.5069 (mendekati 0.5 untuk balanced classes)')
    doc.add_paragraph('• Output dapat diinterpretasikan sebagai probabilitas P(Y=1|X)')
    
    p = doc.add_paragraph()
    run = p.add_run('Logistic Regression selalu menghasilkan probabilitas yang valid dan dapat diinterpretasikan dengan benar.')
    run.italic = True
    
    doc.add_page_break()
    
    doc.add_heading('3.4 Perbandingan Model', level=2)
    
    doc.add_paragraph('Perbandingan performa kedua model:')
    
    # Comparison table
    table = doc.add_table(rows=8, cols=4)
    table.style = 'Light Grid Accent 1'
    
    # Header
    table.rows[0].cells[0].text = 'Metrik'
    table.rows[0].cells[1].text = 'Linear Regression'
    table.rows[0].cells[2].text = 'Logistic Regression'
    table.rows[0].cells[3].text = 'Difference'
    for i in range(4):
        for run in table.rows[0].cells[i].paragraphs[0].runs:
            run.bold = True
        table.rows[0].cells[i].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    comparison_data = [
        ('Accuracy', '0.8380', '0.8340', '-0.0040'),
        ('Precision (Class 0)', '0.8548', '0.8536', '-0.0012'),
        ('Precision (Class 1)', '0.8224', '0.8161', '-0.0063'),
        ('Recall (Class 0)', '0.8175', '0.8095', '-0.0079'),
        ('Recall (Class 1)', '0.8589', '0.8589', '0.0000'),
        ('F1-Score (Class 0)', '0.8357', '0.8310', '-0.0047'),
        ('F1-Score (Class 1)', '0.8402', '0.8369', '-0.0033')
    ]
    
    for i, (metric, linear, logistic, diff) in enumerate(comparison_data, 1):
        table.rows[i].cells[0].text = metric
        table.rows[i].cells[1].text = linear
        table.rows[i].cells[2].text = logistic
        table.rows[i].cells[3].text = diff
        for run in table.rows[i].cells[0].paragraphs[0].runs:
            run.bold = True
        for j in range(1, 4):
            table.rows[i].cells[j].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_paragraph()
    
    # Add decision boundary visualization
    img_path = 'chapter_31_4/outputs/decision_boundary.png'
    if os.path.exists(img_path):
        doc.add_paragraph('Gambar 2. Decision Boundary: Linear vs Logistic Regression', style='Caption')
        doc.add_picture(img_path, width=Inches(6))
        last_paragraph = doc.paragraphs[-1]
        last_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_paragraph()
    
    # Key findings box
    p = doc.add_paragraph()
    run = p.add_run('🔍 Temuan Kunci:')
    run.bold = True
    run.font.size = Pt(12)
    run.font.color.rgb = RGBColor(0, 51, 102)
    
    doc.add_paragraph('1. Kedua metode memberikan akurasi yang praktis SAMA (~83.6%)')
    doc.add_paragraph('2. Perbedaan akurasi hanya 0.40% (tidak signifikan)')
    doc.add_paragraph('3. Confusion matrix kedua model sangat mirip')
    doc.add_paragraph('4. Decision boundary keduanya hampir identik dalam hal lokasi')
    
    doc.add_page_break()

def add_section_4_discussion(doc):
    """Section 4: Discussion"""
    doc.add_heading('4. PEMBAHASAN', level=1)
    
    doc.add_heading('4.1 Mengapa Akurasi Hampir Sama?', level=2)
    
    text = """Hasil menunjukkan bahwa Linear Regression dan Logistic Regression memberikan akurasi yang hampir 
identik (83.80% vs 83.40%). Hal ini terjadi karena beberapa faktor:"""
    doc.add_paragraph(text)
    
    doc.add_paragraph('1. Data Linearly Separable: Kedua kelas dapat dipisahkan dengan baik menggunakan decision boundary linear')
    doc.add_paragraph('2. Well-Separated Distributions: Jarak antara mean kedua kelas (μ₁ - μ₀ = 2) cukup besar dibanding standar deviasi (σ = 1)')
    doc.add_paragraph('3. Balanced Classes: Proporsi kelas seimbang (50:50) mengurangi bias')
    doc.add_paragraph('4. Moderate Overlap: Meskipun ada overlap, sebagian besar data dapat diklasifikasi dengan benar')
    
    doc.add_paragraph()
    
    p = doc.add_paragraph()
    run = p.add_run('Kesimpulan Teoritis:')
    run.bold = True
    
    text = """Ketika kelas well-separated dan data linearly separable, Linear Regression dengan threshold 0.5 
dapat memberikan performa yang mirip dengan Logistic Regression dalam hal akurasi."""
    doc.add_paragraph(text)
    
    doc.add_heading('4.2 Perbedaan Fundamental', level=2)
    
    doc.add_paragraph('Meskipun akurasi sama, terdapat perbedaan fundamental:')
    
    # Differences table
    table = doc.add_table(rows=6, cols=3)
    table.style = 'Light Grid Accent 1'
    
    # Header
    table.rows[0].cells[0].text = 'Aspek'
    table.rows[0].cells[1].text = 'Linear Regression'
    table.rows[0].cells[2].text = 'Logistic Regression'
    for i in range(3):
        for run in table.rows[0].cells[i].paragraphs[0].runs:
            run.bold = True
        table.rows[0].cells[i].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    diff_data = [
        ('Output Range', '(-∞, +∞)\nBisa < 0 atau > 1', '[0, 1]\nSelalu valid'),
        ('Interpretasi', 'Tidak bisa sebagai probabilitas', 'Valid sebagai P(Y=1|X)'),
        ('Fungsi Link', 'Identity: ŷ = Xβ', 'Logit: log(p/(1-p)) = Xβ'),
        ('Loss Function', 'Squared Error (OLS)', 'Log-loss (Cross-entropy)'),
        ('Estimation', 'Closed-form solution', 'Iterative (e.g., Newton-Raphson)')
    ]
    
    for i, (aspect, linear, logistic) in enumerate(diff_data, 1):
        table.rows[i].cells[0].text = aspect
        table.rows[i].cells[1].text = linear
        table.rows[i].cells[2].text = logistic
        for run in table.rows[i].cells[0].paragraphs[0].runs:
            run.bold = True
    
    doc.add_paragraph()
    
    doc.add_heading('4.3 Kapan Logistic Regression Lebih Superior?', level=2)
    
    doc.add_paragraph('Logistic Regression memiliki keunggulan dalam kasus:')
    
    advantages = [
        ('Probabilistic Interpretation', 
         'Output dapat diinterpretasikan sebagai probabilitas, penting untuk decision making dengan uncertainty'),
        ('Probability Calibration', 
         'Probabilitas yang dihasilkan lebih well-calibrated, cocok untuk confidence estimation'),
        ('Extreme Values', 
         'Tidak sensitif terhadap extreme values karena sigmoid function meng-bound output'),
        ('Multiple Classes', 
         'Dapat dengan mudah diperluas ke multinomial logistic regression (softmax)'),
        ('Theoretical Foundation', 
         'Berdasarkan framework probabilistik yang solid (Bernoulli distribution)')
    ]
    
    for title, desc in advantages:
        p = doc.add_paragraph(style='List Bullet')
        p.add_run(f'{title}: ').bold = True
        p.add_run(desc)
    
    doc.add_heading('4.4 Problem dengan Linear Regression untuk Klasifikasi', level=2)
    
    doc.add_paragraph('Hasil menunjukkan masalah dengan Linear Regression:')
    
    # Problems table
    table = doc.add_table(rows=4, cols=2)
    table.style = 'Light Grid Accent 1'
    
    # Header
    table.rows[0].cells[0].text = 'Masalah'
    table.rows[0].cells[1].text = 'Dampak'
    for i in range(2):
        for run in table.rows[0].cells[i].paragraphs[0].runs:
            run.bold = True
    
    problems = [
        ('Prediksi < 0', '45 sampel (9.0%) memiliki probabilitas negatif - tidak valid!'),
        ('Prediksi > 1', '39 sampel (7.8%) memiliki probabilitas > 100% - tidak masuk akal!'),
        ('Invalid Range', '84 sampel (16.8%) total tidak dapat diinterpretasikan sebagai probabilitas')
    ]
    
    for i, (problem, impact) in enumerate(problems, 1):
        table.rows[i].cells[0].text = problem
        table.rows[i].cells[1].text = impact
        for run in table.rows[i].cells[0].paragraphs[0].runs:
            run.bold = True
    
    doc.add_paragraph()
    
    p = doc.add_paragraph()
    run = p.add_run('⚠️ Implikasi: ')
    run.bold = True
    run.font.color.rgb = RGBColor(255, 0, 0)
    run = p.add_run('Meskipun akurasi sama, Linear Regression tidak dapat digunakan untuk estimasi probabilitas atau confidence scoring.')
    
    doc.add_page_break()

def add_section_5_conclusion(doc):
    """Section 5: Conclusion"""
    doc.add_heading('5. KESIMPULAN', level=1)
    
    doc.add_heading('5.1 Jawaban Research Question', level=2)
    
    p = doc.add_paragraph()
    run = p.add_run('Pertanyaan: ')
    run.bold = True
    run = p.add_run('Apakah Linear Regression dan Logistic Regression memberikan akurasi yang sama?')
    run.italic = True
    
    doc.add_paragraph()
    
    p = doc.add_paragraph()
    run = p.add_run('Jawaban: ')
    run.bold = True
    run.font.color.rgb = RGBColor(0, 128, 0)
    
    text = """YA, untuk dataset ini kedua metode memberikan akurasi yang praktis SAMA:
    
    • Linear Regression: 83.80%
    • Logistic Regression: 83.40%
    • Perbedaan: 0.40% (tidak signifikan)
    
Hal ini terjadi karena kelas well-separated dan linearly separable."""
    doc.add_paragraph(text)
    
    doc.add_heading('5.2 Kesimpulan Utama', level=2)
    
    conclusions = [
        'Untuk klasifikasi sederhana dengan kelas yang well-separated, Linear Regression dapat memberikan akurasi yang mirip dengan Logistic Regression',
        'NAMUN, Logistic Regression tetap lebih superior karena menghasilkan probabilitas yang valid dan dapat diinterpretasikan',
        'Linear Regression menghasilkan 16.8% prediksi di luar rentang [0,1], yang tidak valid sebagai probabilitas',
        'Logistic Regression memiliki theoretical foundation yang lebih solid untuk masalah klasifikasi',
        'Dalam praktik, Logistic Regression harus selalu dipilih untuk klasifikasi, terutama ketika probabilistic interpretation penting'
    ]
    
    for i, conclusion in enumerate(conclusions, 1):
        doc.add_paragraph(f'{i}. {conclusion}')
    
    doc.add_heading('5.3 Rekomendasi', level=2)
    
    p = doc.add_paragraph()
    run = p.add_run('Rekomendasi Praktis:')
    run.bold = True
    
    recommendations = [
        'Gunakan Logistic Regression sebagai metode standar untuk klasifikasi biner',
        'Linear Regression dapat dipertimbangkan hanya untuk quick prototyping jika akurasi saja yang dibutuhkan',
        'Jika confidence atau probability estimation dibutuhkan, HANYA gunakan Logistic Regression',
        'Untuk non-linearly separable data, pertimbangkan metode advanced: SVM, Neural Networks, Tree-based methods'
    ]
    
    for rec in recommendations:
        p = doc.add_paragraph(f'• {rec}')
    
    doc.add_page_break()

def add_section_6_appendix(doc):
    """Section 6: Appendix"""
    doc.add_heading('6. LAMPIRAN', level=1)
    
    doc.add_heading('6.1 Code Implementation', level=2)
    
    doc.add_paragraph('Fungsi make_data() untuk membangkitkan dataset:')
    
    code1 = """def make_data(n=1000, p=0.5, mu_0=0, mu_1=2, sigma=1, seed=42):
    np.random.seed(seed)
    y = np.random.binomial(1, p, n)
    x = np.where(y == 1,
                 np.random.normal(mu_1, sigma, n),
                 np.random.normal(mu_0, sigma, n))
    return pd.DataFrame({'x': x, 'y': y})"""
    
    p = doc.add_paragraph(code1)
    p.style = 'Intense Quote'
    for run in p.runs:
        run.font.name = 'Courier New'
        run.font.size = Pt(9)
    
    doc.add_paragraph()
    
    doc.add_paragraph('Training Linear Regression:')
    
    code2 = """from sklearn.linear_model import LinearRegression

linear_model = LinearRegression()
linear_model.fit(X_train, y_train)
linear_pred_continuous = linear_model.predict(X_test)
linear_pred = (linear_pred_continuous >= 0.5).astype(int)"""
    
    p = doc.add_paragraph(code2)
    p.style = 'Intense Quote'
    for run in p.runs:
        run.font.name = 'Courier New'
        run.font.size = Pt(9)
    
    doc.add_paragraph()
    
    doc.add_paragraph('Training Logistic Regression:')
    
    code3 = """from sklearn.linear_model import LogisticRegression

logistic_model = LogisticRegression()
logistic_model.fit(X_train, y_train)
logistic_pred_proba = logistic_model.predict_proba(X_test)[:, 1]
logistic_pred = (logistic_pred_proba >= 0.5).astype(int)"""
    
    p = doc.add_paragraph(code3)
    p.style = 'Intense Quote'
    for run in p.runs:
        run.font.name = 'Courier New'
        run.font.size = Pt(9)
    
    doc.add_heading('6.2 Statistical Details', level=2)
    
    doc.add_paragraph('Formula Sigmoid (Logistic Function):')
    
    p = doc.add_paragraph()
    run = p.add_run('σ(z) = 1 / (1 + e^(-z))')
    run.font.name = 'Cambria Math'
    run.font.size = Pt(11)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_paragraph()
    
    doc.add_paragraph('Properties:')
    doc.add_paragraph('• lim(z→-∞) σ(z) = 0')
    doc.add_paragraph('• lim(z→+∞) σ(z) = 1')
    doc.add_paragraph('• σ(0) = 0.5')
    doc.add_paragraph('• Monotonically increasing')
    
    doc.add_paragraph()
    
    doc.add_paragraph('Log-Likelihood Function untuk Logistic Regression:')
    
    p = doc.add_paragraph()
    run = p.add_run('ℓ(β) = Σ[yᵢ log(pᵢ) + (1-yᵢ) log(1-pᵢ)]')
    run.font.name = 'Cambria Math'
    run.font.size = Pt(11)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_paragraph()
    
    doc.add_paragraph('where pᵢ = σ(β₀ + β₁xᵢ)')
    
    doc.add_heading('6.3 Referensi', level=2)
    
    references = [
        'Irizarry, R. A. (2020). Introduction to Data Science: Data Analysis and Prediction Algorithms with R. CRC Press.',
        'James, G., Witten, D., Hastie, T., & Tibshirani, R. (2013). An Introduction to Statistical Learning. Springer.',
        'Bishop, C. M. (2006). Pattern Recognition and Machine Learning. Springer.',
        'Murphy, K. P. (2012). Machine Learning: A Probabilistic Perspective. MIT Press.',
        'Scikit-learn Documentation: https://scikit-learn.org/stable/modules/linear_model.html'
    ]
    
    for i, ref in enumerate(references, 1):
        doc.add_paragraph(f'[{i}] {ref}')

def generate_report():
    """Main function to generate the complete report"""
    print("="*80)
    print("GENERATING WORD REPORT FOR EXERCISE 31.4")
    print("="*80)
    print()
    
    # Create document
    doc = Document()
    
    # Set default font
    style = doc.styles['Normal']
    style.font.name = 'Calibri'
    style.font.size = Pt(11)
    
    print("Adding header...")
    create_header(doc)
    
    print("Adding Section 1: Introduction...")
    add_section_1_introduction(doc)
    
    print("Adding Section 2: Methodology...")
    add_section_2_methodology(doc)
    
    print("Adding Section 3: Results...")
    add_section_3_results(doc)
    
    print("Adding Section 4: Discussion...")
    add_section_4_discussion(doc)
    
    print("Adding Section 5: Conclusion...")
    add_section_5_conclusion(doc)
    
    print("Adding Section 6: Appendix...")
    add_section_6_appendix(doc)
    
    # Save document
    output_file = 'Exercise_31_4_Logistic_Regression_Report.docx'
    doc.save(output_file)
    
    print()
    print("="*80)
    print(f"✓ Report saved: {output_file}")
    print("="*80)
    print()
    print("REPORT CONTENTS:")
    print("1. Pendahuluan (Latar Belakang, Tujuan, Research Question)")
    print("2. Metodologi (Dataset, Model Description, Evaluation Metrics)")
    print("3. Hasil Analisis (Data Distribution, Linear Results, Logistic Results, Comparison)")
    print("4. Pembahasan (Why Similar Accuracy, Fundamental Differences, When Logistic Superior)")
    print("5. Kesimpulan (Answer to Research Question, Main Conclusions, Recommendations)")
    print("6. Lampiran (Code Implementation, Statistical Details, References)")
    print()
    print("Total pages: ~18-20 pages")
    print("Language: Indonesian")
    print("Includes: 2 visualizations (data distribution, decision boundary)")
    print("Tables: 10+ comparison and result tables")

if __name__ == "__main__":
    generate_report()
