# Quick Start Guide

## 🚀 Mulai Cepat

### 1. Clone/Download Project
```bash
cd "D:\S2\Algoritma Kecerdasan Buatan\dosen3"
```

### 2. Install Dependencies
```bash
pip install pandas numpy scikit-learn matplotlib seaborn scipy pdfplumber python-docx reportlab
```

### 3. Jalankan Main Program
```bash
python main.py
```

---

## 📖 Menu Pilihan

Setelah menjalankan `main.py`, Anda akan melihat menu interaktif:

### [R] Run Specific Exercise
Jalankan satu exercise tertentu:
- Input: `27.5`, `31.2`, `31.4`, atau `34.5`
- Output: Hasil analisis dan visualisasi

### [G] Generate Specific Report
Generate report Word untuk exercise tertentu:
- Input: `27.5`, `31.2`, `31.4`, atau `34.5`
- Output: File .docx di folder `reports/`

### [A] Run ALL Exercises
Jalankan semua 4 exercises sekaligus:
- Duration: ~5-10 menit
- Output: Semua visualisasi dan hasil

### [B] Generate ALL Reports
Generate semua 4 reports sekaligus:
- Duration: ~2-3 menit
- Output: 4 file .docx (~70 halaman total)

### [F] Full Execution
Run semua exercises + generate semua reports:
- Duration: ~7-13 menit
- Output: Lengkap (visualisasi + reports)

### [S] Show Project Structure
Tampilkan struktur folder dan statistik project

### [Q] Quit
Keluar dari program

---

## 💡 Tips

### Running Specific Exercise Only
Jika hanya ingin menjalankan satu exercise:

```bash
# Exercise 27.5
cd exercises/chapter 27_5
python exercise_27_5.py

# Exercise 31.2
cd exercises/chapter 31_2
python exercise_31_2.py

# Exercise 31.4
cd exercises
python exercise_31_4.py

# Exercise 34.5
cd exercises
python exercise_34_5.py
```

### Generating Report Only
Jika sudah run exercise dan hanya perlu generate report:

```bash
# Report 27.5
python utils/generate_report_word.py

# Report 31.2
cd exercises/chapter 31_2
python generate_report_31_2.py

# Report 31.4
cd exercises
python generate_report_31_4.py

# Report 34.5
cd exercises
python generate_report_34_5.py
```

---

## 📁 Output Locations

### Visualizations
```
exercises/
├── chapter 27_5/outputs/       # Exercise 27.5 plots
├── chapter 31_2/outputs/       # Exercise 31.2 plots
├── chapter_34_5/outputs/       # Exercise 34.5 plots
└── chapter_31_4/outputs/       # Exercise 31.4 plots (created on run)
```

### Reports
```
reports/
├── Exercise_27_5_Updated_Results.docx
├── Exercise_31_2_Linear_Regression_Report.docx
├── Exercise_31_4_Logistic_Regression_Report.docx
└── Exercise_34_5_K-Means_Clustering_Report.docx
```

---

## ⚠️ Troubleshooting

### Error: Module not found
```bash
# Install missing library
pip install [library-name]
```

### Error: Permission denied
```bash
# Close Word documents if open
# Run as administrator if needed
```

### Error: File not found
```bash
# Make sure you're in the correct directory
cd "D:\S2\Algoritma Kecerdasan Buatan\dosen3"
```

### Python not recognized
```bash
# Use full path
C:/Python313/python.exe main.py
```

---

## 🎯 Workflow Recommended

### First Time Setup
1. Install dependencies
2. Run `python main.py`
3. Choose `[F]` Full Execution
4. Wait for completion (~10 minutes)
5. Check `reports/` folder

### Regular Usage
1. Run `python main.py`
2. Choose specific exercise `[R]`
3. Generate specific report `[G]`
4. Review results

### Quick Check
1. Run `python main.py`
2. Choose `[S]` Show Structure
3. Check completion status

---

## 📧 Support

For issues or questions:
- Check README.md for detailed documentation
- Review exercise code in `exercises/` folder
- Check output logs for error messages

---

**Happy Learning! 🎓**
