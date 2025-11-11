"""
Generate Updated PDF Report dengan Hasil Aktual dari Dataset
"""
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, Image
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from datetime import datetime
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

def create_updated_report():
    """Membuat laporan PDF dengan hasil aktual"""
    
    # Setup dokumen
    doc = SimpleDocTemplate(
        "Exercise_27_5_Updated_Results.pdf",
        pagesize=letter,
        rightMargin=72,
        leftMargin=72,
        topMargin=72,
        bottomMargin=18,
    )
    
    # Container untuk story
    story = []
    
    # Styles
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#1f4788'),
        spaceAfter=30,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    
    heading1_style = ParagraphStyle(
        'CustomHeading1',
        parent=styles['Heading1'],
        fontSize=16,
        textColor=colors.HexColor('#1f4788'),
        spaceAfter=12,
        spaceBefore=12,
        fontName='Helvetica-Bold'
    )
    
    heading2_style = ParagraphStyle(
        'CustomHeading2',
        parent=styles['Heading2'],
        fontSize=14,
        textColor=colors.HexColor('#2e5c8a'),
        spaceAfter=10,
        spaceBefore=10,
        fontName='Helvetica-Bold'
    )
    
    body_style = ParagraphStyle(
        'CustomBody',
        parent=styles['BodyText'],
        fontSize=11,
        spaceAfter=12,
        alignment=TA_JUSTIFY,
        leading=16
    )
    
    code_style = ParagraphStyle(
        'Code',
        parent=styles['Code'],
        fontSize=9,
        fontName='Courier',
        leftIndent=20,
        spaceAfter=12,
        spaceBefore=6,
        backColor=colors.HexColor('#f5f5f5')
    )
    
    # ========================================================================
    # HALAMAN 1: COVER
    # ========================================================================
    
    story.append(Spacer(1, 1.5*inch))
    
    story.append(Paragraph("EXERCISE 27.5", title_style))
    story.append(Paragraph("Introduction to Machine Learning", styles['Heading2']))
    story.append(Spacer(1, 0.5*inch))
    
    # Info table
    info_data = [
        ['Mata Kuliah', 'Algoritma Kecerdasan Buatan'],
        ['Program', 'S2 Teknik Informatika'],
        ['Semester', 'Awal 2025/2026'],
        ['Chapter', '27 - Introduction to Machine Learning'],
        ['Tanggal', 'November 11, 2025'],
        ['Dataset', 'reported_heights.csv (Data Aktual)'],
    ]
    
    info_table = Table(info_data, colWidths=[2*inch, 3.5*inch])
    info_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#e8f0f7')),
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTNAME', (1, 0), (1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 11),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey),
    ]))
    
    story.append(info_table)
    story.append(Spacer(1, 0.5*inch))
    
    story.append(Paragraph("<b>Dibuat oleh:</b> Devnolife", body_style))
    story.append(Paragraph("<b>Program:</b> S2 Teknik Informatika", body_style))
    story.append(Paragraph("<b>Universitas:</b> Universitas Hasanuddin", body_style))
    
    story.append(PageBreak())
    
    # ========================================================================
    # HALAMAN 2: PENDAHULUAN
    # ========================================================================
    
    story.append(Paragraph("1. Pendahuluan", heading1_style))
    
    intro_text = f"""
    Laporan ini menyajikan solusi untuk Exercise 27.5 dari Chapter 27: Introduction to Machine 
    Learning. Latihan ini fokus pada penggunaan dataset <b>reported_heights</b> untuk memprediksi 
    jenis kelamin mahasiswa berdasarkan variabel <b>type</b> (kehadiran in-class vs online).
    <br/><br/>
    Dataset dikumpulkan dari tiga kelas yang diajarkan di Departemen Ilmu Komputer dan Biostatistik, 
    serta secara remote melalui Extension School. Kelas biostatistik diajarkan pada tahun 2016 
    bersama dengan versi online yang ditawarkan oleh Extension School. Pada tanggal 25 Januari 2016 
    pukul 8:15 AM, selama salah satu kuliah, instruktur meminta mahasiswa untuk mengisi kuesioner 
    jenis kelamin dan tinggi badan. Mahasiswa online mengisi survei selama beberapa hari setelah 
    kuliah diposting online.
    """
    
    story.append(Paragraph(intro_text, body_style))
    story.append(Spacer(1, 0.2*inch))
    
    # ========================================================================
    # DESKRIPSI DATASET
    # ========================================================================
    
    story.append(Paragraph("2. Deskripsi Dataset", heading1_style))
    
    dataset_text = f"""
    Dataset berisi <b>{ACTUAL_RESULTS['total_obs']} observasi</b> dengan struktur sebagai berikut:
    """
    story.append(Paragraph(dataset_text, body_style))
    story.append(Spacer(1, 0.1*inch))
    
    # Tabel struktur dataset
    dataset_structure = [
        ['Variabel', 'Tipe', 'Deskripsi'],
        ['time_stamp', 'Datetime', 'Timestamp saat survei diisi'],
        ['sex', 'Kategorikal', 'Jenis kelamin mahasiswa (Male/Female) - Target variabel'],
        ['type', 'Kategorikal', 'Tipe mahasiswa (inclass/online) - Predictor'],
        ['height', 'Numerik', 'Tinggi badan yang dilaporkan (dalam inci)'],
    ]
    
    dataset_table = Table(dataset_structure, colWidths=[1.5*inch, 1.3*inch, 3*inch])
    dataset_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1f4788')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 11),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 10),
        ('TOPPADDING', (0, 0), (-1, 0), 10),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('FONTSIZE', (0, 1), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 1), (-1, -1), 6),
        ('TOPPADDING', (0, 1), (-1, -1), 6),
    ]))
    
    story.append(dataset_table)
    story.append(Spacer(1, 0.2*inch))
    
    # Distribusi data
    dist_text = f"""
    <b>Distribusi Data:</b><br/>
    • In-class: {ACTUAL_RESULTS['inclass_count']} mahasiswa ({ACTUAL_RESULTS['inclass_count']/ACTUAL_RESULTS['total_obs']*100:.1f}%)<br/>
    • Online: {ACTUAL_RESULTS['online_count']} mahasiswa ({ACTUAL_RESULTS['online_count']/ACTUAL_RESULTS['total_obs']*100:.1f}%)
    """
    story.append(Paragraph(dist_text, body_style))
    
    story.append(PageBreak())
    
    # ========================================================================
    # HALAMAN 3: QUESTION 1 - STATISTIK RINGKASAN
    # ========================================================================
    
    story.append(Paragraph("3. Question 1: Statistik Ringkasan", heading1_style))
    
    q1_question = """
    <b>Pertanyaan:</b> Tunjukkan statistik ringkasan yang mengindikasikan bahwa variabel type 
    bersifat prediktif terhadap sex.
    """
    story.append(Paragraph(q1_question, body_style))
    story.append(Spacer(1, 0.1*inch))
    
    q1_answer = """
    <b>Jawaban:</b><br/>
    Untuk menentukan apakah variabel type bersifat prediktif terhadap sex, kami memeriksa hubungan 
    antara dua variabel kategorikal ini menggunakan tabel kontingensi dan uji chi-square.
    """
    story.append(Paragraph(q1_answer, body_style))
    story.append(Spacer(1, 0.1*inch))
    
    story.append(Paragraph("3.1 Tabel Kontingensi", heading2_style))
    
    # Contingency table
    contingency_data = [
        ['Type', 'Female', 'Male', 'Total'],
        ['inclass', str(ACTUAL_RESULTS['inclass_female']), str(ACTUAL_RESULTS['inclass_male']), str(ACTUAL_RESULTS['inclass_count'])],
        ['online', str(ACTUAL_RESULTS['online_female']), str(ACTUAL_RESULTS['online_male']), str(ACTUAL_RESULTS['online_count'])],
        ['Total', str(ACTUAL_RESULTS['total_female']), str(ACTUAL_RESULTS['total_male']), str(ACTUAL_RESULTS['total_obs'])],
    ]
    
    contingency_table = Table(contingency_data, colWidths=[1.5*inch, 1.3*inch, 1.3*inch, 1.3*inch])
    contingency_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1f4788')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 11),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('BACKGROUND', (0, -1), (-1, -1), colors.HexColor('#e8f0f7')),
        ('FONTNAME', (0, -1), (-1, -1), 'Helvetica-Bold'),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
    ]))
    
    story.append(contingency_table)
    story.append(Spacer(1, 0.2*inch))
    
    story.append(Paragraph("3.2 Proporsi berdasarkan Type", heading2_style))
    
    # Proportions table
    proportions_data = [
        ['Type', '% Female', '% Male'],
        ['inclass', f'{ACTUAL_RESULTS["inclass_prop_female"]:.2f}%', f'{ACTUAL_RESULTS["inclass_prop_male"]:.2f}%'],
        ['online', f'{ACTUAL_RESULTS["online_prop_female"]:.2f}%', f'{ACTUAL_RESULTS["online_prop_male"]:.2f}%'],
    ]
    
    proportions_table = Table(proportions_data, colWidths=[2*inch, 2*inch, 2*inch])
    proportions_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1f4788')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 11),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
    ]))
    
    story.append(proportions_table)
    story.append(Spacer(1, 0.2*inch))
    
    story.append(Paragraph("3.3 Uji Chi-Square untuk Independensi", heading2_style))
    
    chi_text = """
    Kami melakukan uji chi-square untuk menentukan apakah ada hubungan yang signifikan secara 
    statistik antara type dan sex:
    <br/><br/>
    <b>Hipotesis:</b><br/>
    • H₀ (Null): Type dan sex adalah independen<br/>
    • H₁ (Alternative): Type dan sex memiliki asosiasi
    """
    story.append(Paragraph(chi_text, body_style))
    story.append(Spacer(1, 0.1*inch))
    
    # Chi-square results
    chi_results = [
        ['Statistik', 'Nilai'],
        ['Chi-square (χ²)', f'{ACTUAL_RESULTS["chi2"]:.4f}'],
        ['p-value', f'{ACTUAL_RESULTS["p_value"]:.4f}'],
        ['Degrees of freedom', '1'],
        ['Significance level', 'α = 0.05'],
    ]
    
    chi_table = Table(chi_results, colWidths=[3*inch, 2*inch])
    chi_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1f4788')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (0, -1), 'LEFT'),
        ('ALIGN', (1, 0), (1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 11),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
    ]))
    
    story.append(chi_table)
    story.append(Spacer(1, 0.2*inch))
    
    conclusion_text = f"""
    <b>Kesimpulan:</b> Karena p-value ({ACTUAL_RESULTS['p_value']:.4f}) &lt; α (0.05), kami menolak 
    hipotesis null. Terdapat bukti statistik yang <b>sangat kuat</b> bahwa variabel type bersifat 
    prediktif terhadap sex. Secara spesifik, mahasiswa in-class didominasi oleh <b>perempuan</b> 
    ({ACTUAL_RESULTS['inclass_prop_female']:.1f}%), sementara mahasiswa online didominasi oleh 
    <b>laki-laki</b> ({ACTUAL_RESULTS['online_prop_male']:.1f}%).
    """
    story.append(Paragraph(conclusion_text, body_style))
    
    story.append(PageBreak())
    
    # ========================================================================
    # HALAMAN 4: QUESTION 2 - MODEL PREDIKSI
    # ========================================================================
    
    story.append(Paragraph("4. Question 2: Model Prediksi", heading1_style))
    
    q2_question = """
    <b>Pertanyaan:</b> Alih-alih menggunakan height untuk memprediksi sex, gunakan variabel type.
    """
    story.append(Paragraph(q2_question, body_style))
    story.append(Spacer(1, 0.1*inch))
    
    q2_answer = """
    <b>Jawaban:</b><br/>
    Kami membangun model prediksi sederhana berdasarkan majority class dalam setiap kategori type.
    """
    story.append(Paragraph(q2_answer, body_style))
    story.append(Spacer(1, 0.1*inch))
    
    story.append(Paragraph("4.1 Aturan Prediksi", heading2_style))
    
    prediction_text = """
    Berdasarkan analisis data training kami, kami menetapkan aturan prediksi berikut:
    """
    story.append(Paragraph(prediction_text, body_style))
    story.append(Spacer(1, 0.1*inch))
    
    # Prediction rule table
    prediction_rule = [
        ['Type', 'Prediksi', 'Rasional'],
        ['inclass', 'Female', f'{ACTUAL_RESULTS["inclass_prop_female"]:.1f}% mahasiswa in-class adalah perempuan'],
        ['online', 'Male', f'{ACTUAL_RESULTS["online_prop_male"]:.1f}% mahasiswa online adalah laki-laki'],
    ]
    
    prediction_table = Table(prediction_rule, colWidths=[1.3*inch, 1.3*inch, 3.2*inch])
    prediction_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1f4788')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
    ]))
    
    story.append(prediction_table)
    story.append(Spacer(1, 0.2*inch))
    
    story.append(Paragraph("4.2 Implementasi Python", heading2_style))
    
    code_text = """
<font name="Courier" size="9">
# Hitung majority class untuk setiap type
inclass_majority = dat[dat['type'] == 'inclass']['sex'].mode()[0]  # Female
online_majority = dat[dat['type'] == 'online']['sex'].mode()[0]    # Male

def predict_sex(type_value):
    if type_value == 'inclass':
        return inclass_majority  # Female
    else:
        return online_majority   # Male

# Terapkan prediksi
dat['y_hat'] = dat['type'].apply(predict_sex)
</font>
    """
    story.append(Paragraph(code_text, code_style))
    
    story.append(PageBreak())
    
    # ========================================================================
    # HALAMAN 5: QUESTION 3 - CONFUSION MATRIX
    # ========================================================================
    
    story.append(Paragraph("5. Question 3: Confusion Matrix", heading1_style))
    
    q3_question = """
    <b>Pertanyaan:</b> Tampilkan confusion matrix untuk prediksi.
    """
    story.append(Paragraph(q3_question, body_style))
    story.append(Spacer(1, 0.1*inch))
    
    q3_answer = """
    <b>Jawaban:</b><br/>
    Confusion matrix memberikan rincian detail dari prediksi yang benar dan salah:
    """
    story.append(Paragraph(q3_answer, body_style))
    story.append(Spacer(1, 0.1*inch))
    
    # Confusion matrix table
    cm_data = [
        ['', 'Prediksi Female', 'Prediksi Male'],
        ['Aktual Female', str(ACTUAL_RESULTS['tp']), str(ACTUAL_RESULTS['fn'])],
        ['Aktual Male', str(ACTUAL_RESULTS['fp']), str(ACTUAL_RESULTS['tn'])],
    ]
    
    cm_table = Table(cm_data, colWidths=[2*inch, 2*inch, 2*inch])
    cm_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1f4788')),
        ('BACKGROUND', (0, 1), (0, -1), colors.HexColor('#1f4788')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('TEXTCOLOR', (0, 1), (0, -1), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTNAME', (0, 1), (0, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 12),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 10),
        ('TOPPADDING', (0, 0), (-1, -1), 10),
        ('GRID', (0, 0), (-1, -1), 2, colors.black),
        ('BACKGROUND', (1, 1), (1, 1), colors.HexColor('#c8e6c9')),  # TP - green
        ('BACKGROUND', (2, 2), (2, 2), colors.HexColor('#c8e6c9')),  # TN - green
        ('BACKGROUND', (2, 1), (2, 1), colors.HexColor('#ffcdd2')),  # FN - red
        ('BACKGROUND', (1, 2), (1, 2), colors.HexColor('#ffcdd2')),  # FP - red
    ]))
    
    story.append(cm_table)
    story.append(Spacer(1, 0.2*inch))
    
    interpretation_text = f"""
    <b>Interpretasi:</b><br/>
    • <b>True Positives (TP) = {ACTUAL_RESULTS['tp']}</b>: Prediksi benar perempuan sebagai perempuan<br/>
    • <b>True Negatives (TN) = {ACTUAL_RESULTS['tn']}</b>: Prediksi benar laki-laki sebagai laki-laki<br/>
    • <b>False Positives (FP) = {ACTUAL_RESULTS['fp']}</b>: Salah prediksi laki-laki sebagai perempuan<br/>
    • <b>False Negatives (FN) = {ACTUAL_RESULTS['fn']}</b>: Salah prediksi perempuan sebagai laki-laki
    <br/><br/>
    <b>Observasi Kunci:</b> Model berhasil mengidentifikasi {ACTUAL_RESULTS['tp']} perempuan dengan benar 
    dari total {ACTUAL_RESULTS['total_female']} perempuan, dan {ACTUAL_RESULTS['tn']} laki-laki dengan 
    benar dari total {ACTUAL_RESULTS['total_male']} laki-laki. Namun, masih terdapat {ACTUAL_RESULTS['fn']} 
    perempuan yang salah diprediksi sebagai laki-laki.
    """
    story.append(Paragraph(interpretation_text, body_style))
    
    story.append(PageBreak())
    
    # ========================================================================
    # HALAMAN 6: QUESTION 4 - ACCURACY
    # ========================================================================
    
    story.append(Paragraph("6. Question 4: Laporan Akurasi", heading1_style))
    
    q4_question = """
    <b>Pertanyaan:</b> Gunakan fungsi confusionMatrix (atau ekuivalennya) untuk melaporkan akurasi.
    """
    story.append(Paragraph(q4_question, body_style))
    story.append(Spacer(1, 0.1*inch))
    
    # Accuracy table
    accuracy_data = [
        ['Metrik', 'Nilai', 'Formula'],
        ['Overall Accuracy', f'{ACTUAL_RESULTS["accuracy"]:.2f}%', '(TP + TN) / Total'],
        ['Error Rate', f'{100 - ACTUAL_RESULTS["accuracy"]:.2f}%', '(FP + FN) / Total'],
    ]
    
    accuracy_table = Table(accuracy_data, colWidths=[2.2*inch, 1.8*inch, 2*inch])
    accuracy_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1f4788')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (0, -1), 'LEFT'),
        ('ALIGN', (1, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 11),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
    ]))
    
    story.append(accuracy_table)
    story.append(Spacer(1, 0.2*inch))
    
    accuracy_interp = f"""
    <b>Interpretasi:</b><br/>
    Model mencapai overall accuracy sebesar <b>{ACTUAL_RESULTS['accuracy']:.2f}%</b>, yang menunjukkan 
    performa yang cukup baik untuk model sederhana berbasis majority class. Akurasi ini lebih baik 
    daripada tebakan acak (50%) dan jauh lebih baik dari prevalence majority class 
    ({ACTUAL_RESULTS['prevalence_male']:.2f}%).
    <br/><br/>
    Namun, penting untuk dicatat bahwa akurasi saja tidak cukup untuk mengevaluasi performa model, 
    terutama ketika terdapat class imbalance. Kita perlu melihat metrik lain seperti sensitivity, 
    specificity, dan F1-score untuk mendapatkan gambaran lengkap.
    """
    story.append(Paragraph(accuracy_interp, body_style))
    
    story.append(PageBreak())
    
    # ========================================================================
    # HALAMAN 7: QUESTION 5 - SENSITIVITY & SPECIFICITY
    # ========================================================================
    
    story.append(Paragraph("7. Question 5: Sensitivity & Specificity", heading1_style))
    
    q5_question = """
    <b>Pertanyaan:</b> Gunakan fungsi sensitivity dan specificity untuk melaporkan metrik ini.
    """
    story.append(Paragraph(q5_question, body_style))
    story.append(Spacer(1, 0.1*inch))
    
    q5_answer = """
    <b>Jawaban:</b><br/>
    Sensitivity dan specificity memberikan wawasan tentang performa model untuk setiap kelas secara terpisah:
    """
    story.append(Paragraph(q5_answer, body_style))
    story.append(Spacer(1, 0.1*inch))
    
    # Metrics table
    metrics_data = [
        ['Metrik', 'Nilai', 'Formula', 'Interpretasi'],
        ['Sensitivity (Recall)', f'{ACTUAL_RESULTS["sensitivity"]:.2f}%', 'TP/(TP+FN)', 'Deteksi perempuan'],
        ['Specificity', f'{ACTUAL_RESULTS["specificity"]:.2f}%', 'TN/(TN+FP)', 'Deteksi laki-laki'],
        ['Precision (PPV)', f'{ACTUAL_RESULTS["precision"]:.2f}%', 'TP/(TP+FP)', 'Akurasi prediksi Female'],
        ['F1-Score', f'{ACTUAL_RESULTS["f1_score"]:.2f}%', '2×P×R/(P+R)', 'Harmonic mean P & R'],
    ]
    
    metrics_table = Table(metrics_data, colWidths=[1.8*inch, 1*inch, 1.2*inch, 1.8*inch])
    metrics_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1f4788')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (0, -1), 'LEFT'),
        ('ALIGN', (1, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
    ]))
    
    story.append(metrics_table)
    story.append(Spacer(1, 0.2*inch))
    
    story.append(Paragraph("7.1 Definisi Metrik", heading2_style))
    
    definitions = f"""
    <b>Sensitivity (True Positive Rate / Recall):</b> Proporsi perempuan aktual yang teridentifikasi 
    dengan benar sebagai perempuan. Nilai {ACTUAL_RESULTS['sensitivity']:.2f}% menunjukkan model 
    memiliki kemampuan terbatas dalam mendeteksi perempuan.
    <br/><br/>
    <b>Specificity (True Negative Rate):</b> Proporsi laki-laki aktual yang teridentifikasi dengan 
    benar sebagai laki-laki. Nilai {ACTUAL_RESULTS['specificity']:.2f}% menunjukkan model sangat baik 
    dalam mengidentifikasi laki-laki.
    <br/><br/>
    <b>Precision (Positive Predictive Value):</b> Proporsi prediksi perempuan yang benar-benar perempuan. 
    Nilai {ACTUAL_RESULTS['precision']:.2f}% menunjukkan bahwa ketika model memprediksi perempuan, 
    prediksi tersebut cukup akurat.
    <br/><br/>
    <b>F1-Score:</b> Harmonic mean dari precision dan recall yang memberikan ukuran seimbang. Nilai 
    {ACTUAL_RESULTS['f1_score']:.2f}% menunjukkan performa yang rendah ketika mempertimbangkan kedua 
    metrik.
    """
    story.append(Paragraph(definitions, body_style))
    story.append(Spacer(1, 0.2*inch))
    
    story.append(Paragraph("7.2 Analisis Kritis", heading2_style))
    
    critical_analysis = f"""
    <b>Masalah yang Teridentifikasi:</b><br/>
    • <b>Imbalanced Performance:</b> Model menunjukkan specificity yang sangat tinggi 
    ({ACTUAL_RESULTS['specificity']:.2f}%) namun sensitivity yang rendah ({ACTUAL_RESULTS['sensitivity']:.2f}%)<br/>
    • <b>Class Imbalance Effect:</b> Dataset memiliki lebih banyak laki-laki ({ACTUAL_RESULTS['prevalence_male']:.2f}%) 
    dibanding perempuan ({ACTUAL_RESULTS['prevalence_female']:.2f}%)<br/>
    • <b>Majority Class Bias:</b> Model cenderung memprediksi class yang lebih prevalent (laki-laki untuk online)
    <br/><br/>
    <b>Akar Masalah:</b><br/>
    Aturan prediksi sederhana kita (majority class voting) bekerja dengan baik untuk mahasiswa in-class 
    (memprediksi Female) karena {ACTUAL_RESULTS['inclass_prop_female']:.1f}% adalah perempuan. Namun, 
    untuk mahasiswa online yang jauh lebih banyak ({ACTUAL_RESULTS['online_count']} dari {ACTUAL_RESULTS['total_obs']}), 
    model memprediksi Male karena {ACTUAL_RESULTS['online_prop_male']:.1f}% adalah laki-laki.
    <br/><br/>
    <b>Implikasi:</b><br/>
    Ini mendemonstrasikan mengapa overall accuracy saja tidak cukup untuk mengevaluasi model klasifikasi, 
    terutama dengan class imbalance. Kita perlu mempertimbangkan sensitivity, specificity, dan metrik 
    seimbang seperti F1-score.
    """
    story.append(Paragraph(critical_analysis, body_style))
    
    story.append(PageBreak())
    
    # ========================================================================
    # HALAMAN 8: QUESTION 6 - PREVALENCE
    # ========================================================================
    
    story.append(Paragraph("8. Question 6: Prevalence", heading1_style))
    
    q6_question = """
    <b>Pertanyaan:</b> Berapa prevalence (% perempuan) dalam dataset?
    """
    story.append(Paragraph(q6_question, body_style))
    story.append(Spacer(1, 0.1*inch))
    
    # Prevalence table
    prevalence_data = [
        ['Kategori', 'Jumlah', 'Persentase'],
        ['Female', str(ACTUAL_RESULTS['total_female']), f'{ACTUAL_RESULTS["prevalence_female"]:.2f}%'],
        ['Male', str(ACTUAL_RESULTS['total_male']), f'{ACTUAL_RESULTS["prevalence_male"]:.2f}%'],
        ['Total', str(ACTUAL_RESULTS['total_obs']), '100.00%'],
    ]
    
    prevalence_table = Table(prevalence_data, colWidths=[2*inch, 2*inch, 2*inch])
    prevalence_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1f4788')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 11),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('BACKGROUND', (0, -1), (-1, -1), colors.HexColor('#e8f0f7')),
        ('FONTNAME', (0, -1), (-1, -1), 'Helvetica-Bold'),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
    ]))
    
    story.append(prevalence_table)
    story.append(Spacer(1, 0.2*inch))
    
    prevalence_text = f"""
    <b>Temuan Kunci:</b> Prevalence perempuan dalam dataset adalah <b>{ACTUAL_RESULTS['prevalence_female']:.2f}%</b>, 
    sementara laki-laki mencakup <b>{ACTUAL_RESULTS['prevalence_male']:.2f}%</b>. Class imbalance ini 
    merupakan faktor signifikan yang mempengaruhi performa model kita.
    <br/><br/>
    <b>Dampak pada Performa Model:</b><br/>
    • Distribusi yang tidak seimbang (rasio sekitar 3.4:1) menjelaskan mengapa strategi "prediksi majority 
    class" naif menghasilkan akurasi {ACTUAL_RESULTS['accuracy']:.2f}%<br/>
    • Perbedaan prevalence lebih mencolok pada grup in-class ({ACTUAL_RESULTS['inclass_prop_female']:.1f}% perempuan) 
    dibanding grup online ({ACTUAL_RESULTS['online_prop_female']:.1f}% perempuan)<br/>
    • Overall prevalence sangat penting saat menginterpretasikan metrik precision dan sensitivity
    <br/><br/>
    <b>Prevalence dalam Konteks:</b><br/>
    Dalam machine learning, prevalence (juga disebut prior probability) sangat penting untuk memahami 
    performa model. Model yang hanya memprediksi majority class akan mencapai akurasi sama dengan 
    prevalence class tersebut. Dalam kasus kita, model yang memprediksi semua sebagai Male akan 
    mencapai {ACTUAL_RESULTS['prevalence_male']:.2f}% akurasi, namun model kita mencapai 
    {ACTUAL_RESULTS['accuracy']:.2f}% dengan memanfaatkan informasi dari variabel type.
    """
    story.append(Paragraph(prevalence_text, body_style))
    
    story.append(PageBreak())
    
    # ========================================================================
    # HALAMAN 9: VISUALISASI
    # ========================================================================
    
    story.append(Paragraph("9. Visualisasi Data", heading1_style))
    
    viz_text = """
    Visualisasi berikut memberikan wawasan grafis tentang dataset dan performa model:
    """
    story.append(Paragraph(viz_text, body_style))
    story.append(Spacer(1, 0.2*inch))
    
    # Check if visualization exists
    viz_path = "outputs/exercise_27_5_visualizations.png"
    if os.path.exists(viz_path):
        img = Image(viz_path, width=6.5*inch, height=4.8*inch)
        story.append(img)
        story.append(Spacer(1, 0.1*inch))
        
        caption = """
        <i>Gambar 1: Visualisasi komprehensif hasil Exercise 27.5. (Kiri-atas) Distribusi jenis kelamin 
        berdasarkan type menunjukkan imbalance yang jelas, terutama pada grup in-class yang didominasi 
        perempuan. (Kanan-atas) Heatmap confusion matrix mengungkapkan pattern prediksi model. 
        (Kiri-bawah) Proporsi normalized menunjukkan distribusi gender yang berbeda antara mahasiswa 
        in-class dan online. (Kanan-bawah) Perbandingan metrik performa menunjukkan specificity tinggi 
        namun sensitivity rendah.</i>
        """
        story.append(Paragraph(caption, body_style))
    else:
        note = """
        <i>Catatan: Visualisasi akan muncul setelah menjalankan script exercise_27_5.py</i>
        """
        story.append(Paragraph(note, body_style))
    
    story.append(PageBreak())
    
    # ========================================================================
    # HALAMAN 10: KESIMPULAN
    # ========================================================================
    
    story.append(Paragraph("10. Kesimpulan dan Pembelajaran Kunci", heading1_style))
    
    story.append(Paragraph("10.1 Ringkasan Temuan", heading2_style))
    
    summary = f"""
    Latihan ini mendemonstrasikan konsep fundamental dalam evaluasi machine learning melalui masalah 
    klasifikasi biner. Temuan kunci meliputi:
    <br/><br/>
    <b>1. Hubungan Statistik:</b> Uji chi-square (χ² = {ACTUAL_RESULTS['chi2']:.4f}, p = {ACTUAL_RESULTS['p_value']:.4f}) 
    mengkonfirmasi bahwa variabel type secara statistik bersifat prediktif terhadap sex.
    <br/><br/>
    <b>2. Performa Model:</b> Model prediksi majority-class sederhana kita mencapai akurasi 
    {ACTUAL_RESULTS['accuracy']:.2f}%, namun ini menutupi masalah performa spesifik class.
    <br/><br/>
    <b>3. Efek Class Imbalance:</b> Prevalence laki-laki {ACTUAL_RESULTS['prevalence_male']:.2f}% 
    menciptakan bias terhadap prediksi laki-laki, menghasilkan specificity sempurna 
    ({ACTUAL_RESULTS['specificity']:.2f}%) namun sensitivity rendah ({ACTUAL_RESULTS['sensitivity']:.2f}%).
    <br/><br/>
    <b>4. Keterbatasan Metrik:</b> Overall accuracy saja bersifat menyesatkan—dapat tinggi bahkan ketika 
    model gagal sepenuhnya memprediksi satu class.
    """
    story.append(Paragraph(summary, body_style))
    story.append(Spacer(1, 0.2*inch))
    
    story.append(Paragraph("10.2 Pembelajaran Kunci dari Chapter 27", heading2_style))
    
    learnings = """
    <b>1. Pentingnya Multiple Evaluation Metrics:</b><br/>
    Selalu periksa sensitivity, specificity, dan precision bersama overall accuracy. Model dapat memiliki 
    akurasi tinggi namun tidak berguna untuk aplikasi praktis.
    <br/><br/>
    <b>2. Memahami Confusion Matrices:</b><br/>
    Confusion matrix memberikan gambaran lengkap performa model dengan menunjukkan semua empat kemungkinan 
    outcome (TP, TN, FP, FN).
    <br/><br/>
    <b>3. Tantangan Class Imbalance:</b><br/>
    Ketika classes tidak seimbang, simple majority voting dapat mencapai akurasi yang wajar namun 
    sepenuhnya mengabaikan minority class. Ini sangat problematik ketika minority class penting 
    (misalnya, deteksi penyakit).
    <br/><br/>
    <b>4. Prevalence Matters:</b><br/>
    Prevalence setiap class mempengaruhi cara kita menginterpretasikan metrik seperti precision dan 
    harus mempengaruhi pilihan metrik evaluasi kita.
    <br/><br/>
    <b>5. Kebutuhan Algorithm yang Lebih Baik:</b><br/>
    Latihan ini memotivasi kebutuhan akan algoritma machine learning yang lebih sophisticated yang 
    dapat menangani class imbalance dan membuat prediksi lebih nuanced di luar simple majority voting.
    """
    story.append(Paragraph(learnings, body_style))
    story.append(Spacer(1, 0.2*inch))
    
    story.append(Paragraph("10.3 Rekomendasi untuk Perbaikan", heading2_style))
    
    recommendations = """
    Untuk meningkatkan performa model, kita bisa:
    <br/><br/>
    <b>1. Gunakan Algorithm yang Lebih Sophisticated:</b> Implementasikan logistic regression, decision 
    trees, atau algoritma lain yang dapat belajar decision boundaries yang lebih kompleks.
    <br/><br/>
    <b>2. Tambahkan Lebih Banyak Features:</b> Inkorporasikan data height (seperti yang dimaksud awalnya) 
    atau fitur relevan lain untuk meningkatkan daya prediktif.
    <br/><br/>
    <b>3. Tangani Class Imbalance:</b> Terapkan teknik seperti:<br/>
    • Oversampling minority class (perempuan)<br/>
    • Undersampling majority class (laki-laki)<br/>
    • Menggunakan class weights dalam model<br/>
    • Synthetic data generation (SMOTE)
    <br/><br/>
    <b>4. Optimasi untuk F1-Score:</b> Alih-alih memaksimalkan akurasi, optimasi untuk metrik yang 
    menyeimbangkan precision dan recall.
    <br/><br/>
    <b>5. Set Appropriate Thresholds:</b> Untuk model probabilistik, sesuaikan prediction thresholds 
    untuk mencapai trade-off sensitivity-specificity yang diinginkan.
    """
    story.append(Paragraph(recommendations, body_style))
    
    story.append(PageBreak())
    
    # ========================================================================
    # HALAMAN 11: APPENDIX
    # ========================================================================
    
    story.append(Paragraph("Appendix A: Kode Python Lengkap", heading1_style))
    
    appendix_text = """
    Implementasi Python lengkap yang digunakan untuk menyelesaikan latihan ini tersedia dalam file 
    script pendamping: <b>exercise_27_5.py</b>
    <br/><br/>
    <b>Library utama yang digunakan:</b><br/>
    • <b>pandas</b> - Manipulasi dan analisis data<br/>
    • <b>numpy</b> - Komputasi numerik<br/>
    • <b>scikit-learn</b> - Metrik dan evaluasi machine learning<br/>
    • <b>matplotlib & seaborn</b> - Visualisasi data<br/>
    • <b>scipy</b> - Uji statistik (chi-square)
    <br/><br/>
    Kode mendemonstrasikan best practices dalam:<br/>
    • Preprocessing data dan feature engineering<br/>
    • Evaluasi model menggunakan multiple metrics<br/>
    • Statistical hypothesis testing<br/>
    • Visualisasi dan reporting profesional
    <br/><br/>
    <b>Dataset:</b><br/>
    Dataset aktual <b>reported_heights.csv</b> berisi {ACTUAL_RESULTS['total_obs']} observasi dengan 
    distribusi:<br/>
    • In-class: {ACTUAL_RESULTS['inclass_count']} mahasiswa<br/>
    • Online: {ACTUAL_RESULTS['online_count']} mahasiswa<br/>
    • Female: {ACTUAL_RESULTS['total_female']} ({ACTUAL_RESULTS['prevalence_female']:.2f}%)<br/>
    • Male: {ACTUAL_RESULTS['total_male']} ({ACTUAL_RESULTS['prevalence_male']:.2f}%)
    """
    story.append(Paragraph(appendix_text, body_style))
    story.append(Spacer(1, 0.3*inch))
    
    story.append(Paragraph("Referensi", heading1_style))
    
    references = """
    1. Rafael A. Irizarry. (2023). <i>Introduction to Data Science: Data Analysis and Prediction 
    Algorithms with R</i>. Chapter 27: Introduction to Machine Learning. Available at: 
    https://rafalab.dfci.harvard.edu/dsbook/
    <br/><br/>
    2. James, G., Witten, D., Hastie, T., & Tibshirani, R. (2021). <i>An Introduction to Statistical 
    Learning with Applications in R</i>. 2nd Edition. Springer.
    <br/><br/>
    3. Pedregosa, F., et al. (2011). Scikit-learn: Machine Learning in Python. <i>Journal of Machine 
    Learning Research</i>, 12, 2825-2830.
    <br/><br/>
    4. Sokolova, M., & Lapalme, G. (2009). A systematic analysis of performance measures for 
    classification tasks. <i>Information Processing & Management</i>, 45(4), 427-437.
    <br/><br/>
    5. Hastie, T., Tibshirani, R., & Friedman, J. (2009). <i>The Elements of Statistical Learning: 
    Data Mining, Inference, and Prediction</i>. 2nd Edition. Springer.
    """
    story.append(Paragraph(references, body_style))
    
    # Build PDF
    doc.build(story)
    print("✅ PDF laporan berhasil dibuat: Exercise_27_5_Updated_Results.pdf")

if __name__ == "__main__":
    print("="*80)
    print("MEMBUAT LAPORAN PDF DENGAN HASIL AKTUAL")
    print("="*80)
    print()
    
    create_updated_report()
    
    print()
    print("="*80)
    print("SELESAI!")
    print("="*80)
