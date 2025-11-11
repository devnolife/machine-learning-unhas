# Algoritma Kecerdasan Buatan - Data Science Exercises

**Author:** Devnolife  
**Program:** S2 Teknik Informatika  
**University:** Universitas Hasanuddin  
**Date:** November 11, 2025  
**Reference:** Introduction to Data Science by Rafael A. Irizarry

---

## 📋 Table of Contents

1. [Overview](#overview)
2. [Project Structure](#project-structure)
3. [Exercises](#exercises)
4. [Installation](#installation)
5. [Usage](#usage)
6. [Reports](#reports)
7. [Technologies](#technologies)

---

## 🎯 Overview

This repository contains implementations of Data Science exercises from the textbook "Introduction to Data Science" by Rafael A. Irizarry. The project includes:

- ✅ **4 Complete Exercises** from different chapters
- ✅ **Machine Learning Algorithms**: Classification, Regression, Clustering
- ✅ **Statistical Analysis**: RMSE analysis, Chi-square tests, ANOVA
- ✅ **Professional Reports**: Comprehensive Word documents in Indonesian
- ✅ **Visualizations**: High-quality plots and charts
- ✅ **Centralized Runner**: Main program for easy execution

---

## 📁 Project Structure

```
dosen3/
├── main.py                          # 🎮 Main program - centralized runner
├── README.md                        # 📖 This file
│
├── exercises/                       # 💻 All exercise implementations
│   ├── chapter 27_5/
│   │   ├── exercise_27_5.py        # Classification (Height → Gender)
│   │   ├── reported_heights.csv     # Dataset (1,095 observations)
│   │   └── outputs/                 # Confusion matrix, distributions
│   │
│   ├── chapter 31_2/
│   │   ├── exercise_31_2.py        # Linear Regression RMSE Analysis
│   │   ├── generate_report_31_2.py # Report generator
│   │   └── outputs/                 # RMSE plots, boxplots
│   │
│   ├── chapter_34_5/
│   │   └── outputs/                 # Clustering visualizations
│   │
│   ├── exercise_31_4.py            # Logistic vs Linear Regression
│   ├── generate_report_31_4.py     # Report generator
│   ├── exercise_34_5.py            # K-Means Clustering
│   └── generate_report_34_5.py     # Report generator
│
├── reports/                         # 📄 Generated Word reports
│   ├── Exercise_27_5_Updated_Results.docx          (15+ pages)
│   ├── Exercise_31_2_Linear_Regression_Report.docx (15+ pages)
│   ├── Exercise_31_4_Logistic_Regression_Report.docx (18-20 pages)
│   └── Exercise_34_5_K-Means_Clustering_Report.docx (20-22 pages)
│
├── materials/                       # 📚 Course materials
│   ├── datasciencebook-567.pdf     # Exercise 31.4 reference
│   └── datasciencebook-672.pdf     # Exercise 34.5 reference
│
└── utils/                           # 🛠️ Utility scripts
    ├── extract_pdf.py              # PDF text extraction
    ├── generate_report_updated.py  # PDF report generator
    └── generate_report_word.py     # Word report generator (27.5)
```

---

## 📝 Exercises

### Exercise 27.5 - Binary Classification
**Chapter:** 27 - Smoothing  
**Topic:** Predicting Gender from Height Type  
**Dataset:** reported_heights.csv (1,095 observations)

**Key Results:**
- Accuracy: **78.54%**
- Sensitivity: 10.48%
- Specificity: 98.47%
- Chi-square test: p < 0.0001 (significant)

**Findings:** Type (inclass/online) significantly predicts sex, but with class imbalance challenges.

---

### Exercise 31.2 - Linear Regression RMSE
**Chapter:** 31 - Linear Models  
**Topic:** RMSE Behavior vs Dataset Size  
**Analysis:** Monte Carlo simulation (100 repetitions per size)

**Key Results:**
- RMSE Average: **Constant** (~2.6) across dataset sizes
- RMSE Std Dev: **Decreases 90.67%** (100→10,000)
- ANOVA test: p = 0.846 (confirms constant mean)

**Findings:** RMSE mean is independent of sample size, but variance decreases dramatically.

---

### Exercise 31.4 - Logistic vs Linear Regression
**Chapter:** 31 - Linear Models  
**Topic:** Comparing Methods for Binary Classification  
**Dataset:** Synthetic (1,000 samples, 2 normal distributions)

**Key Results:**
- Linear Regression: **83.80%** accuracy
- Logistic Regression: **83.40%** accuracy
- Difference: **0.40%** (practically identical)

**Findings:** Both methods achieve similar accuracy when classes are well-separated, BUT:
- Linear: 16.8% predictions outside [0,1] ❌
- Logistic: All predictions valid probabilities [0,1] ✅

---

### Exercise 34.5 - K-Means Clustering
**Chapter:** 34 - Clustering  
**Topic:** Tissue Gene Expression Analysis  
**Dataset:** 39 samples, 7 tissue types, 500 genes

**Key Results:**
- **Perfect Clustering:** ARI = 1.0, NMI = 1.0 (4 out of 5 runs)
- Silhouette Score: **0.307** (excellent)
- Stability: ARI CV = 4.14%, NMI CV = 2.25%

**Findings:** K-Means perfectly identifies all 7 tissue types based on gene expression patterns!

---

## 🚀 Installation

### Prerequisites
- Python 3.13.2 or higher
- Windows OS (path configurations for Windows)

### Required Libraries

```bash
pip install pandas numpy scikit-learn matplotlib seaborn scipy pdfplumber python-docx reportlab
```

### Library Versions
- pandas: Data manipulation
- numpy: Numerical computing
- scikit-learn: Machine learning algorithms
- matplotlib: Basic plotting
- seaborn: Statistical visualizations
- scipy: Statistical tests
- pdfplumber: PDF text extraction
- python-docx: Word document generation
- reportlab: PDF report generation

---

## 💻 Usage

### Method 1: Using Main Program (Recommended)

```bash
# Run the centralized main program
python main.py
```

**Interactive Menu:**
```
[R] Run specific exercise
[G] Generate specific report
[A] Run ALL exercises
[B] Generate ALL reports
[F] Full execution (run all + generate all)
[S] Show project structure
[Q] Quit
```

### Method 2: Running Individual Exercises

#### Exercise 27.5
```bash
cd exercises/chapter 27_5
python exercise_27_5.py
cd ../..
python utils/generate_report_word.py
```

#### Exercise 31.2
```bash
cd exercises/chapter 31_2
python exercise_31_2.py
python generate_report_31_2.py
```

#### Exercise 31.4
```bash
cd exercises
python exercise_31_4.py
python generate_report_31_4.py
```

#### Exercise 34.5
```bash
cd exercises
python exercise_34_5.py
python generate_report_34_5.py
```

---

## 📊 Reports

All reports are generated in **Indonesian language** with professional formatting:

### Report Features:
- ✅ Comprehensive analysis (15-22 pages each)
- ✅ Executive summary
- ✅ Methodology explanation
- ✅ Statistical analysis with tables
- ✅ High-quality visualizations
- ✅ Discussion and interpretation
- ✅ Conclusions and recommendations
- ✅ Code implementation appendix
- ✅ References

### Report Locations:
All reports are saved in the `reports/` directory:
- `Exercise_27_5_Updated_Results.docx`
- `Exercise_31_2_Linear_Regression_Report.docx`
- `Exercise_31_4_Logistic_Regression_Report.docx`
- `Exercise_34_5_K-Means_Clustering_Report.docx`

**Total:** ~70 pages of comprehensive documentation

---

## 🛠️ Technologies

### Machine Learning Algorithms:
- **Classification:** Logistic Regression, Linear Regression
- **Regression:** Ordinary Least Squares (OLS)
- **Clustering:** K-Means with k-means++ initialization

### Statistical Methods:
- Chi-square test of independence
- ANOVA (Analysis of Variance)
- Confusion Matrix analysis
- Cross-validation
- Monte Carlo simulation

### Evaluation Metrics:
- **Classification:** Accuracy, Precision, Recall, F1-Score, Sensitivity, Specificity
- **Regression:** RMSE (Root Mean Squared Error), R²
- **Clustering:** Silhouette Score, Adjusted Rand Index (ARI), Normalized Mutual Information (NMI)

### Visualization:
- Distribution plots (histograms, density plots)
- Confusion matrices (heatmaps)
- Decision boundaries
- RMSE analysis plots
- Clustering visualizations (PCA projections)
- Contingency table heatmaps

---

## 📈 Results Summary

| Exercise | Algorithm | Key Metric | Result | Status |
|----------|-----------|------------|--------|--------|
| 27.5 | Classification | Accuracy | 78.54% | ✅ Complete |
| 31.2 | Linear Regression | RMSE Trend | Constant mean | ✅ Complete |
| 31.4 | Log vs Linear | Accuracy | 83.6% (both) | ✅ Complete |
| 34.5 | K-Means | ARI/NMI | 1.0 (perfect) | ✅ Complete |

---

## 👨‍💻 Author

**Devnolife**
- Program: S2 Teknik Informatika
- University: Universitas Hasanuddin
- Course: Algoritma Kecerdasan Buatan
- Date: November 11, 2025

---

## 📚 References

1. Irizarry, R. A. (2020). *Introduction to Data Science: Data Analysis and Prediction Algorithms with R.* CRC Press.
2. James, G., Witten, D., Hastie, T., & Tibshirani, R. (2013). *An Introduction to Statistical Learning.* Springer.
3. Scikit-learn Documentation: https://scikit-learn.org/
4. Python Data Science Handbook: https://jakevdp.github.io/PythonDataScienceHandbook/

---

## 📝 License

Educational project for academic purposes.

---

## 🙏 Acknowledgments

- Rafael A. Irizarry for the excellent textbook
- Scikit-learn community for robust ML implementations
- Universitas Hasanuddin for academic support

---

**Last Updated:** November 11, 2025
