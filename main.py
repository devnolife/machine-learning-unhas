"""
MAIN PROGRAM - ALGORITMA KECERDASAN BUATAN
Data Science Exercises Implementation

Author: Devnolife
Program: S2 Teknik Informatika
University: Universitas Hasanuddin
Date: November 11, 2025

This main program provides a centralized interface to run all exercises
and generate their corresponding reports.
"""

import os
import sys
import subprocess
from datetime import datetime

class ExerciseRunner:
    """
    Central runner for all Data Science exercises
    """
    
    def __init__(self):
        self.base_dir = os.path.dirname(os.path.abspath(__file__))
        self.exercises_dir = os.path.join(self.base_dir, "exercises")
        self.reports_dir = os.path.join(self.base_dir, "reports")
        self.python_exe = "C:/Python313/python.exe"
        
        # Exercise configurations
        self.exercises = {
            "27.5": {
                "name": "Classification - Height Gender Prediction",
                "script": os.path.join(self.exercises_dir, "chapter 27_5", "exercise_27_5.py"),
                "report_generator": os.path.join(self.base_dir, "utils", "generate_report_word.py"),
                "report_file": "Exercise_27_5_Updated_Results.docx",
                "description": "Binary classification using type to predict sex"
            },
            "31.2": {
                "name": "Linear Regression - RMSE Analysis",
                "script": os.path.join(self.exercises_dir, "chapter 31_2", "exercise_31_2.py"),
                "report_generator": os.path.join(self.exercises_dir, "chapter 31_2", "generate_report_31_2.py"),
                "report_file": "Exercise_31_2_Linear_Regression_Report.docx",
                "description": "Analyzing RMSE behavior with varying dataset sizes"
            },
            "31.4": {
                "name": "Logistic Regression Comparison",
                "script": os.path.join(self.exercises_dir, "exercise_31_4.py"),
                "report_generator": os.path.join(self.exercises_dir, "generate_report_31_4.py"),
                "report_file": "Exercise_31_4_Logistic_Regression_Report.docx",
                "description": "Comparing Linear vs Logistic Regression for classification"
            },
            "34.5": {
                "name": "K-Means Clustering",
                "script": os.path.join(self.exercises_dir, "exercise_34_5.py"),
                "report_generator": os.path.join(self.exercises_dir, "generate_report_34_5.py"),
                "report_file": "Exercise_34_5_K-Means_Clustering_Report.docx",
                "description": "Tissue gene expression clustering analysis"
            }
        }
    
    def print_header(self):
        """Print program header"""
        print("=" * 80)
        print(" " * 15 + "ALGORITMA KECERDASAN BUATAN - EXERCISE RUNNER")
        print("=" * 80)
        print(f"Author: Devnolife")
        print(f"Program: S2 Teknik Informatika - Universitas Hasanuddin")
        print(f"Date: {datetime.now().strftime('%d %B %Y')}")
        print("=" * 80)
        print()
    
    def print_menu(self):
        """Print main menu"""
        print("\n" + "=" * 80)
        print(" " * 30 + "MAIN MENU")
        print("=" * 80)
        print()
        print("Available Exercises:")
        print("-" * 80)
        
        for key, ex in sorted(self.exercises.items()):
            print(f"\n[{key}] {ex['name']}")
            print(f"     {ex['description']}")
            report_path = os.path.join(self.reports_dir, ex['report_file'])
            status = "✓ COMPLETED" if os.path.exists(report_path) else "○ Not run yet"
            print(f"     Status: {status}")
        
        print("\n" + "-" * 80)
        print("\nActions:")
        print("  [R] Run specific exercise")
        print("  [G] Generate specific report")
        print("  [A] Run ALL exercises")
        print("  [B] Generate ALL reports")
        print("  [F] Full execution (run all + generate all reports)")
        print("  [S] Show project structure")
        print("  [Q] Quit")
        print("=" * 80)
    
    def run_exercise(self, exercise_key):
        """Run a specific exercise"""
        if exercise_key not in self.exercises:
            print(f"\n✗ Error: Exercise {exercise_key} not found!")
            return False
        
        ex = self.exercises[exercise_key]
        
        print("\n" + "=" * 80)
        print(f"RUNNING EXERCISE {exercise_key}: {ex['name']}")
        print("=" * 80)
        print(f"Description: {ex['description']}")
        print(f"Script: {os.path.basename(ex['script'])}")
        print("-" * 80)
        print()
        
        try:
            # Run the exercise script
            result = subprocess.run(
                [self.python_exe, ex['script']],
                cwd=self.base_dir,
                capture_output=False,
                text=True
            )
            
            if result.returncode == 0:
                print("\n" + "=" * 80)
                print(f"✓ Exercise {exercise_key} completed successfully!")
                print("=" * 80)
                return True
            else:
                print("\n" + "=" * 80)
                print(f"✗ Exercise {exercise_key} failed with error code {result.returncode}")
                print("=" * 80)
                return False
                
        except Exception as e:
            print(f"\n✗ Error running exercise: {str(e)}")
            return False
    
    def generate_report(self, exercise_key):
        """Generate report for a specific exercise"""
        if exercise_key not in self.exercises:
            print(f"\n✗ Error: Exercise {exercise_key} not found!")
            return False
        
        ex = self.exercises[exercise_key]
        
        print("\n" + "=" * 80)
        print(f"GENERATING REPORT FOR EXERCISE {exercise_key}")
        print("=" * 80)
        print(f"Report: {ex['report_file']}")
        print("-" * 80)
        print()
        
        try:
            # Run the report generator
            result = subprocess.run(
                [self.python_exe, ex['report_generator']],
                cwd=self.base_dir,
                capture_output=False,
                text=True
            )
            
            if result.returncode == 0:
                report_path = os.path.join(self.reports_dir, ex['report_file'])
                if os.path.exists(report_path):
                    print("\n" + "=" * 80)
                    print(f"✓ Report generated successfully!")
                    print(f"Location: reports/{ex['report_file']}")
                    print("=" * 80)
                    return True
                else:
                    print("\n✗ Report file not found after generation")
                    return False
            else:
                print(f"\n✗ Report generation failed with error code {result.returncode}")
                return False
                
        except Exception as e:
            print(f"\n✗ Error generating report: {str(e)}")
            return False
    
    def run_all_exercises(self):
        """Run all exercises"""
        print("\n" + "=" * 80)
        print(" " * 25 + "RUNNING ALL EXERCISES")
        print("=" * 80)
        print()
        
        results = {}
        for key in sorted(self.exercises.keys()):
            success = self.run_exercise(key)
            results[key] = success
            print()
        
        # Summary
        print("\n" + "=" * 80)
        print(" " * 30 + "SUMMARY")
        print("=" * 80)
        for key, success in results.items():
            status = "✓ SUCCESS" if success else "✗ FAILED"
            print(f"Exercise {key}: {status}")
        print("=" * 80)
        
        return all(results.values())
    
    def generate_all_reports(self):
        """Generate all reports"""
        print("\n" + "=" * 80)
        print(" " * 25 + "GENERATING ALL REPORTS")
        print("=" * 80)
        print()
        
        results = {}
        for key in sorted(self.exercises.keys()):
            success = self.generate_report(key)
            results[key] = success
            print()
        
        # Summary
        print("\n" + "=" * 80)
        print(" " * 30 + "SUMMARY")
        print("=" * 80)
        for key, success in results.items():
            status = "✓ SUCCESS" if success else "✗ FAILED"
            print(f"Report {key}: {status}")
        print("=" * 80)
        
        return all(results.values())
    
    def full_execution(self):
        """Run all exercises and generate all reports"""
        print("\n" + "=" * 80)
        print(" " * 25 + "FULL EXECUTION MODE")
        print("=" * 80)
        print("This will run all exercises and generate all reports.")
        print()
        
        # Run all exercises
        print("\n[PHASE 1/2] Running all exercises...")
        exercises_success = self.run_all_exercises()
        
        # Generate all reports
        print("\n[PHASE 2/2] Generating all reports...")
        reports_success = self.generate_all_reports()
        
        # Final summary
        print("\n" + "=" * 80)
        print(" " * 25 + "FULL EXECUTION COMPLETE")
        print("=" * 80)
        if exercises_success and reports_success:
            print("✓ All exercises completed and reports generated successfully!")
        else:
            print("⚠ Some tasks failed. Please check the output above.")
        print("=" * 80)
    
    def show_structure(self):
        """Show project structure"""
        print("\n" + "=" * 80)
        print(" " * 28 + "PROJECT STRUCTURE")
        print("=" * 80)
        print()
        
        structure = """
dosen3/
├── main.py                          # Main program (this file)
├── README.md                        # Project documentation
│
├── exercises/                       # All exercise implementations
│   ├── chapter 27_5/
│   │   ├── exercise_27_5.py        # Exercise 27.5 - Classification
│   │   ├── reported_heights.csv     # Dataset
│   │   └── outputs/                 # Visualizations
│   │
│   ├── chapter 31_2/
│   │   ├── exercise_31_2.py        # Exercise 31.2 - Linear Regression RMSE
│   │   ├── generate_report_31_2.py # Report generator
│   │   └── outputs/                 # Visualizations
│   │
│   ├── chapter_34_5/
│   │   └── outputs/                 # Visualizations
│   │
│   ├── exercise_31_4.py            # Exercise 31.4 - Logistic Regression
│   ├── generate_report_31_4.py     # Report generator
│   │
│   ├── exercise_34_5.py            # Exercise 34.5 - K-Means Clustering
│   └── generate_report_34_5.py     # Report generator
│
├── reports/                         # Generated Word reports
│   ├── Exercise_27_5_Updated_Results.docx
│   ├── Exercise_31_2_Linear_Regression_Report.docx
│   ├── Exercise_31_4_Logistic_Regression_Report.docx
│   └── Exercise_34_5_K-Means_Clustering_Report.docx
│
├── materials/                       # Course materials and PDFs
│   ├── datasciencebook-567.pdf     # Exercise 31.4 reference
│   └── datasciencebook-672.pdf     # Exercise 34.5 reference
│
└── utils/                           # Utility scripts
    ├── extract_pdf.py              # PDF text extraction
    ├── generate_report_updated.py  # PDF report generator
    └── generate_report_word.py     # Word report generator (27.5)
"""
        
        print(structure)
        print("=" * 80)
        
        # Show file counts
        print("\nStatistics:")
        print("-" * 80)
        
        try:
            exercise_count = len([f for f in os.listdir(self.exercises_dir) 
                                 if f.startswith('exercise_') and f.endswith('.py')])
            report_count = len([f for f in os.listdir(self.reports_dir) 
                               if f.endswith('.docx')])
            
            print(f"  Exercises implemented: {exercise_count}")
            print(f"  Reports generated: {report_count}")
            print(f"  Total exercises available: {len(self.exercises)}")
            
            completion = (report_count / len(self.exercises)) * 100
            print(f"  Completion: {completion:.0f}%")
            
        except Exception as e:
            print(f"  (Unable to calculate statistics: {e})")
        
        print("=" * 80)
    
    def run(self):
        """Main program loop"""
        self.print_header()
        
        while True:
            self.print_menu()
            
            choice = input("\nEnter your choice: ").strip().upper()
            
            if choice == 'Q':
                print("\n" + "=" * 80)
                print("Thank you for using Exercise Runner!")
                print("=" * 80)
                break
            
            elif choice == 'R':
                print("\nAvailable exercises: " + ", ".join(sorted(self.exercises.keys())))
                ex_key = input("Enter exercise number (e.g., 27.5): ").strip()
                self.run_exercise(ex_key)
                input("\nPress Enter to continue...")
            
            elif choice == 'G':
                print("\nAvailable exercises: " + ", ".join(sorted(self.exercises.keys())))
                ex_key = input("Enter exercise number (e.g., 27.5): ").strip()
                self.generate_report(ex_key)
                input("\nPress Enter to continue...")
            
            elif choice == 'A':
                confirm = input("\nThis will run ALL exercises. Continue? (y/n): ").strip().lower()
                if confirm == 'y':
                    self.run_all_exercises()
                input("\nPress Enter to continue...")
            
            elif choice == 'B':
                confirm = input("\nThis will generate ALL reports. Continue? (y/n): ").strip().lower()
                if confirm == 'y':
                    self.generate_all_reports()
                input("\nPress Enter to continue...")
            
            elif choice == 'F':
                confirm = input("\nThis will run ALL exercises AND generate ALL reports. Continue? (y/n): ").strip().lower()
                if confirm == 'y':
                    self.full_execution()
                input("\nPress Enter to continue...")
            
            elif choice == 'S':
                self.show_structure()
                input("\nPress Enter to continue...")
            
            else:
                print("\n✗ Invalid choice. Please try again.")
                input("Press Enter to continue...")


def main():
    """Entry point"""
    try:
        runner = ExerciseRunner()
        runner.run()
    except KeyboardInterrupt:
        print("\n\n" + "=" * 80)
        print("Program interrupted by user.")
        print("=" * 80)
    except Exception as e:
        print(f"\n✗ Fatal error: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
