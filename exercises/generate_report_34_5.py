"""
Generate Professional Word Report for Exercise 34.5
K-Means Clustering - Tissue Gene Expression Analysis
"""

import os
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import pandas as pd
from datetime import datetime

def add_styled_paragraph(doc, text, bold=False, size=None, color=None, align=None):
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
    title = doc.add_heading('LAPORAN PRAKTIKUM', level=1)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run('Exercise 34.5 No. 3')
    run.bold = True
    run.font.size = Pt(14)
    
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run('K-Means Clustering: Analisis Tissue Gene Expression')
    run.font.size = Pt(12)
    run.italic = True
    
    doc.add_paragraph()
    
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
        for run in table.rows[i].cells[0].paragraphs[0].runs:
            run.bold = True
    
    doc.add_page_break()

def add_section_1_introduction(doc):
    """Section 1: Introduction"""
    doc.add_heading('1. PENDAHULUAN', level=1)
    
    doc.add_heading('1.1 Latar Belakang', level=2)
    text = """Exercise 34.5 no. 3 dari buku Introduction to Data Science membahas penerapan K-Means 
clustering pada dataset tissue gene expression. K-Means adalah algoritma unsupervised learning yang 
mengelompokkan data menjadi K cluster berdasarkan kesamaan fitur. Dalam konteks gene expression, 
algoritma ini dapat mengidentifikasi tissue types yang memiliki pola ekspresi gen yang serupa."""
    doc.add_paragraph(text)
    
    doc.add_heading('1.2 K-Means Clustering', level=2)
    text = """K-Means adalah algoritma clustering yang bekerja dengan cara:
    
1. Memilih K centroid awal secara random
2. Assign setiap data point ke centroid terdekat
3. Update posisi centroid berdasarkan mean dari cluster members
4. Ulangi langkah 2-3 hingga konvergen

Karakteristik K-Means:
• Simple dan cepat untuk dataset besar
• Sensitive terhadap inisialisasi (dapat menemukan local optima)
• Memerlukan K (jumlah cluster) yang ditentukan sebelumnya
• Menggunakan Euclidean distance sebagai similarity measure"""
    doc.add_paragraph(text)
    
    doc.add_heading('1.3 Tujuan', level=2)
    doc.add_paragraph('Tujuan dari exercise ini adalah:')
    doc.add_paragraph('1. Menjalankan K-Means clustering dengan K=7 pada dataset tissue gene expression', style='List Number')
    doc.add_paragraph('2. Membuat tabel perbandingan antara cluster yang teridentifikasi dengan actual tissue types', style='List Number')
    doc.add_paragraph('3. Menjalankan algoritma beberapa kali untuk melihat variabilitas hasil', style='List Number')
    doc.add_paragraph('4. Menganalisis stabilitas dan konsistensi clustering', style='List Number')
    doc.add_paragraph('5. Mengevaluasi seberapa baik K-Means mengidentifikasi tissue types', style='List Number')
    
    doc.add_heading('1.4 Pertanyaan Research', level=2)
    p = doc.add_paragraph()
    run = p.add_run('Seberapa baik K-Means clustering (K=7) dapat mengidentifikasi tissue types berdasarkan gene expression patterns? Seberapa stabil hasil clustering terhadap random initialization?')
    run.italic = True
    run.font.color.rgb = RGBColor(0, 51, 102)
    
    doc.add_page_break()

def add_section_2_methodology(doc):
    """Section 2: Methodology"""
    doc.add_heading('2. METODOLOGI', level=1)
    
    doc.add_heading('2.1 Dataset', level=2)
    doc.add_paragraph('Dataset tissue gene expression memiliki karakteristik:')
    
    table = doc.add_table(rows=4, cols=2)
    table.style = 'Light Grid Accent 1'
    
    data_info = [
        ('Jumlah Samples', '39 tissue samples'),
        ('Jumlah Genes', '500 genes'),
        ('Tissue Types', '7 types (cerebellum, colon, endometrium, hippocampus, kidney, liver, placenta)'),
        ('Data Format', 'Gene expression matrix (39 × 500)')
    ]
    
    for i, (label, value) in enumerate(data_info):
        table.rows[i].cells[0].text = label
        table.rows[i].cells[1].text = value
        for run in table.rows[i].cells[0].paragraphs[0].runs:
            run.bold = True
    
    doc.add_paragraph()
    
    doc.add_paragraph('Distribusi samples per tissue type:')
    
    table = doc.add_table(rows=8, cols=2)
    table.style = 'Light Grid Accent 1'
    
    table.rows[0].cells[0].text = 'Tissue Type'
    table.rows[0].cells[1].text = 'Number of Samples'
    for i in range(2):
        for run in table.rows[0].cells[i].paragraphs[0].runs:
            run.bold = True
        table.rows[0].cells[i].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    tissues = [
        ('Cerebellum', '8'),
        ('Colon', '7'),
        ('Endometrium', '3'),
        ('Hippocampus', '6'),
        ('Kidney', '8'),
        ('Liver', '5'),
        ('Placenta', '2')
    ]
    
    for i, (tissue, count) in enumerate(tissues, 1):
        table.rows[i].cells[0].text = tissue
        table.rows[i].cells[1].text = count
        table.rows[i].cells[1].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_paragraph()
    
    doc.add_heading('2.2 Preprocessing', level=2)
    text = """Data preprocessing yang dilakukan sesuai dengan instruksi exercise:

1. Remove Row Means
   Menghilangkan mean dari setiap baris (sample) untuk menormalisasi expression levels

2. Standardization
   Menggunakan StandardScaler untuk memastikan semua genes memiliki scale yang sama
   
Formula: x' = (x - μ) / σ

Preprocessing ini penting untuk:
• Menghilangkan systematic biases
• Memastikan semua genes berkontribusi equally ke distance calculation
• Meningkatkan performa clustering"""
    doc.add_paragraph(text)
    
    doc.add_heading('2.3 K-Means Algorithm', level=2)
    text = """Implementasi K-Means dengan parameter:"""
    doc.add_paragraph(text)
    
    table = doc.add_table(rows=5, cols=2)
    table.style = 'Light Grid Accent 1'
    
    params = [
        ('n_clusters (K)', '7 (sesuai jumlah tissue types)'),
        ('init', 'k-means++ (smart initialization)'),
        ('n_init', '10 (10 different initializations)'),
        ('max_iter', '300 (maximum iterations)'),
        ('Number of Runs', '5 runs dengan random states berbeda')
    ]
    
    for i, (param, value) in enumerate(params):
        table.rows[i].cells[0].text = param
        table.rows[i].cells[1].text = value
        for run in table.rows[i].cells[0].paragraphs[0].runs:
            run.bold = True
    
    doc.add_paragraph()
    
    doc.add_heading('2.4 Evaluation Metrics', level=2)
    
    metrics = [
        ('Silhouette Score', 
         'Mengukur seberapa similar suatu object dengan cluster-nya dibanding dengan cluster lain. Range: [-1, 1], nilai lebih tinggi = clustering lebih baik.'),
        ('Adjusted Rand Index (ARI)', 
         'Mengukur similarity antara predicted clusters dan true labels. Range: [-1, 1], dimana 1 = perfect agreement, 0 = random clustering.'),
        ('Normalized Mutual Information (NMI)', 
         'Mengukur mutual information antara cluster assignments dan true labels. Range: [0, 1], dimana 1 = perfect correlation.'),
        ('Inertia', 
         'Within-cluster sum of squared distances. Nilai lebih rendah = clusters lebih compact.'),
        ('Contingency Table', 
         'Cross-tabulation antara predicted clusters dan actual tissue types untuk melihat correspondence.')
    ]
    
    for metric, desc in metrics:
        p = doc.add_paragraph(style='List Bullet')
        p.add_run(f'{metric}: ').bold = True
        p.add_run(desc)
    
    doc.add_page_break()

def add_section_3_results(doc):
    """Section 3: Results"""
    doc.add_heading('3. HASIL ANALISIS', level=1)
    
    doc.add_heading('3.1 Summary Hasil 5 Runs', level=2)
    
    doc.add_paragraph('Hasil dari 5 kali menjalankan K-Means clustering:')
    
    table = doc.add_table(rows=6, cols=5)
    table.style = 'Light Grid Accent 1'
    
    # Header
    headers = ['Run', 'Silhouette', 'ARI', 'NMI', 'Inertia']
    for i, header in enumerate(headers):
        table.rows[0].cells[i].text = header
        for run in table.rows[0].cells[i].paragraphs[0].runs:
            run.bold = True
        table.rows[0].cells[i].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    # Data
    data = [
        ('1', '0.2306', '0.8985', '0.9444', '8820.98'),
        ('2', '0.3074', '1.0000', '1.0000', '8107.90'),
        ('3', '0.3074', '1.0000', '1.0000', '8107.90'),
        ('4', '0.3074', '1.0000', '1.0000', '8107.90'),
        ('5', '0.3074', '1.0000', '1.0000', '8107.90')
    ]
    
    for i, row_data in enumerate(data, 1):
        for j, value in enumerate(row_data):
            table.rows[i].cells[j].text = value
            table.rows[i].cells[j].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_paragraph()
    
    doc.add_heading('3.2 Statistik Across Runs', level=2)
    
    table = doc.add_table(rows=5, cols=5)
    table.style = 'Light Grid Accent 1'
    
    # Header
    headers = ['Metric', 'Mean', 'Std Dev', 'Min', 'Max']
    for i, header in enumerate(headers):
        table.rows[0].cells[i].text = header
        for run in table.rows[0].cells[i].paragraphs[0].runs:
            run.bold = True
        table.rows[0].cells[i].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    # Data
    stats_data = [
        ('Silhouette', '0.2920', '0.0307', '0.2306', '0.3074'),
        ('ARI', '0.9797', '0.0406', '0.8985', '1.0000'),
        ('NMI', '0.9889', '0.0223', '0.9444', '1.0000'),
        ('Inertia', '8250.52', '285.23', '8107.90', '8820.98')
    ]
    
    for i, row_data in enumerate(stats_data, 1):
        for j, value in enumerate(row_data):
            table.rows[i].cells[j].text = value
            if j == 0:
                for run in table.rows[i].cells[j].paragraphs[0].runs:
                    run.bold = True
            else:
                table.rows[i].cells[j].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_paragraph()
    
    doc.add_heading('3.3 Variability Analysis', level=2)
    
    doc.add_paragraph('Coefficient of Variation (CV) untuk setiap metric:')
    
    table = doc.add_table(rows=4, cols=3)
    table.style = 'Light Grid Accent 1'
    
    table.rows[0].cells[0].text = 'Metric'
    table.rows[0].cells[1].text = 'CV (%)'
    table.rows[0].cells[2].text = 'Interpretation'
    for i in range(3):
        for run in table.rows[0].cells[i].paragraphs[0].runs:
            run.bold = True
        table.rows[0].cells[i].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    cv_data = [
        ('Silhouette', '10.52%', 'High Variability'),
        ('ARI', '4.14%', 'Stable'),
        ('NMI', '2.25%', 'Very Stable')
    ]
    
    for i, (metric, cv, interp) in enumerate(cv_data, 1):
        table.rows[i].cells[0].text = metric
        table.rows[i].cells[1].text = cv
        table.rows[i].cells[2].text = interp
        for run in table.rows[i].cells[0].paragraphs[0].runs:
            run.bold = True
        table.rows[i].cells[1].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_paragraph()
    
    # Highlight box
    p = doc.add_paragraph()
    run = p.add_run('🔍 Key Insight:')
    run.bold = True
    run.font.color.rgb = RGBColor(0, 51, 102)
    
    text = """Silhouette Score menunjukkan variabilitas tinggi (CV=10.52%), menandakan bahwa K-Means 
sensitive terhadap initialization. Namun, ARI dan NMI sangat stabil (CV<5%), menunjukkan bahwa meskipun 
cluster assignments berbeda, overall pattern tetap konsisten dengan tissue types."""
    doc.add_paragraph(text)
    
    doc.add_page_break()
    
    doc.add_heading('3.4 Best Run Performance', level=2)
    
    doc.add_paragraph('Run dengan performa terbaik (berdasarkan Silhouette Score):')
    
    table = doc.add_table(rows=4, cols=2)
    table.style = 'Light Grid Accent 1'
    
    best_run = [
        ('Best Run', 'Run 2, 3, 4, 5 (tied)'),
        ('Silhouette Score', '0.3074'),
        ('Adjusted Rand Index', '1.0000 (PERFECT)'),
        ('Normalized Mutual Info', '1.0000 (PERFECT)')
    ]
    
    for i, (label, value) in enumerate(best_run):
        table.rows[i].cells[0].text = label
        table.rows[i].cells[1].text = value
        for run in table.rows[i].cells[0].paragraphs[0].runs:
            run.bold = True
    
    doc.add_paragraph()
    
    p = doc.add_paragraph()
    run = p.add_run('✓ PERFECT CLUSTERING: ')
    run.bold = True
    run.font.color.rgb = RGBColor(0, 128, 0)
    run = p.add_run('Run 2-5 mencapai ARI=1.0 dan NMI=1.0, menunjukkan perfect agreement antara K-Means clusters dan actual tissue types!')
    
    doc.add_paragraph()
    
    doc.add_heading('3.5 Contingency Tables', level=2)
    
    doc.add_paragraph('Contoh Contingency Table dari Run 2 (Best Run):')
    
    table = doc.add_table(rows=8, cols=8)
    table.style = 'Light Grid Accent 1'
    
    # Header
    table.rows[0].cells[0].text = 'Tissue'
    for i in range(7):
        table.rows[0].cells[i+1].text = f'C{i}'
    
    for i in range(8):
        for run in table.rows[0].cells[i].paragraphs[0].runs:
            run.bold = True
        table.rows[0].cells[i].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    # Data from Run 2
    contingency_data = [
        ('Cerebellum', '8', '0', '0', '0', '0', '0', '0'),
        ('Colon', '0', '0', '0', '0', '0', '0', '7'),
        ('Endometrium', '0', '0', '3', '0', '0', '0', '0'),
        ('Hippocampus', '0', '0', '0', '6', '0', '0', '0'),
        ('Kidney', '0', '8', '0', '0', '0', '0', '0'),
        ('Liver', '0', '0', '0', '0', '0', '5', '0'),
        ('Placenta', '0', '0', '0', '0', '2', '0', '0')
    ]
    
    for i, row_data in enumerate(contingency_data, 1):
        table.rows[i].cells[0].text = row_data[0]
        for run in table.rows[i].cells[0].paragraphs[0].runs:
            run.bold = True
        for j in range(1, 8):
            table.rows[i].cells[j].text = row_data[j]
            table.rows[i].cells[j].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
            
            # Highlight diagonal (perfect matches)
            if row_data[j] != '0':
                for run in table.rows[i].cells[j].paragraphs[0].runs:
                    run.font.color.rgb = RGBColor(0, 128, 0)
                    run.bold = True
    
    doc.add_paragraph()
    
    p = doc.add_paragraph()
    run = p.add_run('Interpretasi: ')
    run.bold = True
    text = """Setiap tissue type terkelompokkan sempurna ke dalam satu cluster yang unik. 
Tidak ada tissue sample yang salah diklasifikasikan. Ini menunjukkan bahwa tissue types memiliki 
gene expression patterns yang sangat distinct dan K-Means berhasil mengidentifikasi perbedaan tersebut."""
    run = p.add_run(text)
    
    doc.add_paragraph()
    
    # Add visualizations
    img_path = 'chapter_34_5/outputs/clustering_comparison.png'
    if os.path.exists(img_path):
        doc.add_paragraph('Gambar 1. Perbandingan Clustering Across 5 Runs (PCA Visualization)', style='Caption')
        doc.add_picture(img_path, width=Inches(6.5))
        last_paragraph = doc.paragraphs[-1]
        last_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_page_break()
    
    img_path = 'chapter_34_5/outputs/metrics_comparison.png'
    if os.path.exists(img_path):
        doc.add_paragraph('Gambar 2. Perbandingan Metrics Across Runs', style='Caption')
        doc.add_picture(img_path, width=Inches(6.5))
        last_paragraph = doc.paragraphs[-1]
        last_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_page_break()
    
    img_path = 'chapter_34_5/outputs/contingency_heatmaps.png'
    if os.path.exists(img_path):
        doc.add_paragraph('Gambar 3. Contingency Table Heatmaps untuk Setiap Run', style='Caption')
        doc.add_picture(img_path, width=Inches(6.5))
        last_paragraph = doc.paragraphs[-1]
        last_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_page_break()

def add_section_4_discussion(doc):
    """Section 4: Discussion"""
    doc.add_heading('4. PEMBAHASAN', level=1)
    
    doc.add_heading('4.1 Performa Clustering', level=2)
    
    text = """Hasil menunjukkan bahwa K-Means clustering dengan K=7 sangat efektif untuk dataset ini:

1. Perfect Agreement (Run 2-5)
   • ARI = 1.0: Perfect agreement antara clusters dan tissue labels
   • NMI = 1.0: Perfect information sharing
   • Setiap tissue type teridentifikasi sebagai cluster yang distinct

2. High Quality Clusters
   • Silhouette Score rata-rata = 0.292: Cluster cohesion dan separation baik
   • Tidak ada misclassification pada best runs
   • Clear boundaries antara tissue types

3. Initialization Sensitivity
   • Run 1 menghasilkan performa sedikit lebih rendah (ARI=0.8985)
   • Namun, 4 dari 5 runs mencapai perfect clustering
   • Menunjukkan bahwa global optimum dapat dicapai dengan initialization yang baik"""
    doc.add_paragraph(text)
    
    doc.add_heading('4.2 Mengapa K-Means Berhasil Sangat Baik?', level=2)
    
    reasons = [
        ('Well-Separated Tissues', 
         'Gene expression patterns antar tissue types sangat berbeda, membuat boundaries jelas'),
        ('Appropriate K', 
         'K=7 sesuai dengan jumlah actual tissue types, memungkinkan one-to-one mapping'),
        ('Distinct Expression Profiles', 
         'Setiap tissue memiliki characteristic gene expression signature yang unik'),
        ('Good Preprocessing', 
         'Remove row means dan standardization menghilangkan biases dan menyamakan scales'),
        ('K-means++ Initialization', 
         'Smart initialization meningkatkan probability menemukan global optimum')
    ]
    
    for title, desc in reasons:
        p = doc.add_paragraph(style='List Bullet')
        p.add_run(f'{title}: ').bold = True
        p.add_run(desc)
    
    doc.add_heading('4.3 Variabilitas Across Runs', level=2)
    
    text = """Analisis variabilitas memberikan insights penting:

Silhouette Score (CV=10.52%):
• Menunjukkan variability moderat dalam cluster quality
• Run 1 mendapat local optimum yang suboptimal
• Run 2-5 menemukan global optimum yang sama

ARI dan NMI (CV<5%):
• Sangat stabil, menunjukkan consistent mapping ke tissue types
• Bahkan ketika Silhouette berbeda, tissue identification tetap akurat
• Indicates robust performance despite initialization differences

Implikasi:
• Best practice: Run K-Means multiple times dan pilih yang terbaik
• Dapat menggunakan Silhouette Score untuk memilih best run
• Untuk dataset ini, 80% runs mencapai perfect clustering"""
    doc.add_paragraph(text)
    
    doc.add_heading('4.4 Perbandingan dengan Supervised Learning', level=2)
    
    table = doc.add_table(rows=5, cols=3)
    table.style = 'Light Grid Accent 1'
    
    # Header
    table.rows[0].cells[0].text = 'Aspek'
    table.rows[0].cells[1].text = 'K-Means (Unsupervised)'
    table.rows[0].cells[2].text = 'Supervised Methods'
    for i in range(3):
        for run in table.rows[0].cells[i].paragraphs[0].runs:
            run.bold = True
    
    comparison = [
        ('Labels Required', 'No (discover patterns)', 'Yes (learn from labels)'),
        ('Performance', 'ARI=1.0 (Perfect)', 'Expected ~95-100%'),
        ('Interpretability', 'Cluster meanings inferred', 'Direct prediction'),
        ('Use Case', 'Exploratory analysis', 'Classification tasks')
    ]
    
    for i, (aspect, kmeans, supervised) in enumerate(comparison, 1):
        table.rows[i].cells[0].text = aspect
        table.rows[i].cells[1].text = kmeans
        table.rows[i].cells[2].text = supervised
        for run in table.rows[i].cells[0].paragraphs[0].runs:
            run.bold = True
    
    doc.add_paragraph()
    
    p = doc.add_paragraph()
    run = p.add_run('Key Takeaway: ')
    run.bold = True
    text = """K-Means mencapai perfect clustering tanpa menggunakan tissue labels! Ini menunjukkan 
bahwa unsupervised learning dapat sangat powerful ketika data memiliki natural groupings yang jelas."""
    run = p.add_run(text)
    
    doc.add_page_break()

def add_section_5_conclusion(doc):
    """Section 5: Conclusion"""
    doc.add_heading('5. KESIMPULAN', level=1)
    
    doc.add_heading('5.1 Jawaban Research Question', level=2)
    
    p = doc.add_paragraph()
    run = p.add_run('Pertanyaan: ')
    run.bold = True
    run = p.add_run('Seberapa baik K-Means clustering (K=7) dapat mengidentifikasi tissue types? Seberapa stabil hasil clustering?')
    run.italic = True
    
    doc.add_paragraph()
    
    p = doc.add_paragraph()
    run = p.add_run('Jawaban: ')
    run.bold = True
    run.font.color.rgb = RGBColor(0, 128, 0)
    
    text = """K-Means clustering SANGAT BERHASIL mengidentifikasi tissue types:

Performa:
• 4 dari 5 runs (80%) mencapai PERFECT CLUSTERING (ARI=1.0, NMI=1.0)
• Average Silhouette Score = 0.292 (clustering quality baik)
• Tidak ada tissue sample yang misclassified pada best runs

Stabilitas:
• ARI dan NMI sangat stabil (CV<5%)
• Silhouette menunjukkan moderate variability (CV=10.52%)
• Variability berasal dari local vs global optima
• Best practice: run multiple times dan pilih best result"""
    doc.add_paragraph(text)
    
    doc.add_heading('5.2 Kesimpulan Utama', level=2)
    
    conclusions = [
        'K-Means dengan K=7 berhasil PERFECTLY identify semua 7 tissue types dalam 80% runs',
        'Setiap tissue type memiliki distinct gene expression profile yang dapat dideteksi oleh K-Means',
        'Algoritma sensitive terhadap initialization, namun k-means++ initialization sangat efektif',
        'Preprocessing (remove row means + standardization) crucial untuk clustering success',
        'Unsupervised learning (K-Means) dapat achieve perfect accuracy tanpa menggunakan labels'
    ]
    
    for i, conclusion in enumerate(conclusions, 1):
        doc.add_paragraph(f'{i}. {conclusion}')
    
    doc.add_heading('5.3 Implikasi Praktis', level=2)
    
    p = doc.add_paragraph()
    run = p.add_run('Implikasi untuk Gene Expression Analysis:')
    run.bold = True
    
    implications = [
        'K-Means dapat digunakan untuk tissue type identification without labeled data',
        'Algoritma ini cocok untuk exploratory analysis dalam biological data',
        'Multiple runs recommended untuk memastikan menemukan global optimum',
        'Silhouette Score berguna untuk selecting best clustering result',
        'Hasil dapat digunakan untuk validasi biological hypotheses tentang tissue similarity'
    ]
    
    for imp in implications:
        doc.add_paragraph(f'• {imp}')
    
    doc.add_heading('5.4 Rekomendasi', level=2)
    
    recommendations = [
        ('Best Practices', 
         'Selalu run K-Means multiple times (5-10 runs) dan pilih hasil dengan Silhouette Score tertinggi'),
        ('Choosing K', 
         'Jika jumlah tissue types tidak diketahui, gunakan Elbow method atau Silhouette analysis untuk determine optimal K'),
        ('Alternative Methods', 
         'Untuk dataset yang lebih complex, consider hierarchical clustering atau DBSCAN sebagai comparison'),
        ('Validation', 
         'Gunakan multiple metrics (Silhouette, ARI, NMI) untuk comprehensive evaluation')
    ]
    
    for title, desc in recommendations:
        p = doc.add_paragraph(style='List Bullet')
        p.add_run(f'{title}: ').bold = True
        p.add_run(desc)
    
    doc.add_page_break()

def add_section_6_appendix(doc):
    """Section 6: Appendix"""
    doc.add_heading('6. LAMPIRAN', level=1)
    
    doc.add_heading('6.1 K-Means Algorithm Details', level=2)
    
    doc.add_paragraph('Pseudocode:')
    
    code = """1. Initialize: Select K centroids randomly (or use k-means++)
2. Repeat until convergence:
   a. Assignment step:
      For each data point x_i:
          Assign x_i to cluster j where j = argmin ||x_i - μ_j||²
   
   b. Update step:
      For each cluster j:
          μ_j = mean of all points assigned to cluster j
          
3. Return: Cluster assignments and final centroids"""
    
    p = doc.add_paragraph(code)
    p.style = 'Intense Quote'
    for run in p.runs:
        run.font.name = 'Courier New'
        run.font.size = Pt(9)
    
    doc.add_paragraph()
    
    doc.add_heading('6.2 Python Implementation', level=2)
    
    code2 = """from sklearn.cluster import KMeans

# Initialize K-Means
kmeans = KMeans(
    n_clusters=7,
    init='k-means++',
    n_init=10,
    max_iter=300,
    random_state=42
)

# Fit and predict
clusters = kmeans.fit_predict(X)

# Get cluster centers
centroids = kmeans.cluster_centers_

# Evaluate
from sklearn.metrics import silhouette_score
score = silhouette_score(X, clusters)"""
    
    p = doc.add_paragraph(code2)
    p.style = 'Intense Quote'
    for run in p.runs:
        run.font.name = 'Courier New'
        run.font.size = Pt(9)
    
    doc.add_heading('6.3 Evaluation Metrics Formulas', level=2)
    
    doc.add_paragraph('Silhouette Score:')
    p = doc.add_paragraph()
    run = p.add_run('s(i) = (b(i) - a(i)) / max(a(i), b(i))')
    run.font.name = 'Cambria Math'
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_paragraph('where:')
    doc.add_paragraph('• a(i) = average distance to points in same cluster')
    doc.add_paragraph('• b(i) = average distance to points in nearest cluster')
    
    doc.add_paragraph()
    
    doc.add_paragraph('Adjusted Rand Index:')
    p = doc.add_paragraph()
    run = p.add_run('ARI = (RI - Expected_RI) / (max(RI) - Expected_RI)')
    run.font.name = 'Cambria Math'
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_paragraph()
    
    doc.add_paragraph('Normalized Mutual Information:')
    p = doc.add_paragraph()
    run = p.add_run('NMI = MI(U,V) / sqrt(H(U) × H(V))')
    run.font.name = 'Cambria Math'
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_heading('6.4 Referensi', level=2)
    
    references = [
        'Irizarry, R. A. (2020). Introduction to Data Science: Data Analysis and Prediction Algorithms with R. CRC Press.',
        'MacQueen, J. (1967). Some methods for classification and analysis of multivariate observations. Proceedings of the Fifth Berkeley Symposium on Mathematical Statistics and Probability.',
        'Arthur, D., & Vassilvitskii, S. (2007). k-means++: The advantages of careful seeding. Proceedings of the Eighteenth Annual ACM-SIAM Symposium on Discrete Algorithms.',
        'Rousseeuw, P. J. (1987). Silhouettes: A graphical aid to the interpretation and validation of cluster analysis. Journal of Computational and Applied Mathematics.',
        'Scikit-learn Documentation: https://scikit-learn.org/stable/modules/clustering.html'
    ]
    
    for i, ref in enumerate(references, 1):
        doc.add_paragraph(f'[{i}] {ref}')

def generate_report():
    """Main function to generate the complete report"""
    print("="*80)
    print("GENERATING WORD REPORT FOR EXERCISE 34.5")
    print("="*80)
    print()
    
    doc = Document()
    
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
    
    output_file = 'Exercise_34_5_K-Means_Clustering_Report.docx'
    doc.save(output_file)
    
    print()
    print("="*80)
    print(f"✓ Report saved: {output_file}")
    print("="*80)
    print()
    print("REPORT CONTENTS:")
    print("1. Pendahuluan (Background, K-Means Algorithm, Tujuan, Research Question)")
    print("2. Metodologi (Dataset, Preprocessing, K-Means Parameters, Evaluation Metrics)")
    print("3. Hasil Analisis (Summary 5 Runs, Statistics, Variability, Best Run, Contingency Tables)")
    print("4. Pembahasan (Performance Analysis, Why Successful, Variability Discussion)")
    print("5. Kesimpulan (Answer to Research Question, Main Conclusions, Practical Implications)")
    print("6. Lampiran (Algorithm Details, Python Code, Formulas, References)")
    print()
    print("Total pages: ~20-22 pages")
    print("Language: Indonesian")
    print("Includes: 3 visualizations (clustering comparison, metrics, contingency heatmaps)")
    print("Tables: 12+ comparison and result tables")

if __name__ == "__main__":
    generate_report()
