# 📊 Python Project 4 — Exam Score Analysis System

<div align="center">

![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-Repository-181717?style=for-the-badge&logo=github&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

A simple yet powerful **command-line application** to analyze student exam marks — complete with validation, statistics, grade distribution, and search functionality.

[View Repository](https://github.com/dhyeykakadiya71-dotcom/python-project/tree/main/python%20project%204) · [Report Bug](https://github.com/dhyeykakadiya71-dotcom/python-project/issues) · [Request Feature](https://github.com/dhyeykakadiya71-dotcom/python-project/issues)

</div>

---

## 📖 About the Project

**Exam Score Analysis System** is a Python console application that allows users to enter marks for any number of students (0–100), validates every input, and generates a detailed, formatted **Exam Score Analysis Report**.

It calculates key statistics such as highest, lowest, and average marks, pass/fail counts, grade distribution, and more — then lets the user search for a specific mark within the dataset. The project is built to demonstrate strong fundamentals in Python, including lists, loops, conditionals, list comprehensions, sorting, and exception handling.

---

## ✨ Features

- ✅ Accepts marks for **any number of students**
- ✅ Validates marks — only accepts values between **0 and 100**
- ✅ Handles invalid input gracefully using **exception handling**
- ✅ Calculates key statistics:
  - Total Students
  - Highest Marks
  - Lowest Marks
  - Average Marks
  - Number of Passed Students
  - Number of Failed Students
  - Students Scoring Exactly 100
  - Pass Percentage
- ✅ Displays marks in:
  - Ascending Order
  - Descending Order
- ✅ Finds:
  - Second Highest Marks
  - Second Lowest Marks
- ✅ Checks:
  - Whether all students passed
  - Whether any student failed
- ✅ Shows **Grade Distribution** (A–F)
- ✅ Allows searching whether a particular mark exists in the list
- ✅ Generates a clean, formatted final report

---

## 🎓 Grade Distribution Criteria

| Grade | Marks Range   |
|:-----:|:--------------|
| A     | 90 – 100      |
| B     | 80 – 89       |
| C     | 70 – 79       |
| D     | 60 – 69       |
| E     | 40 – 59       |
| F     | Below 40      |

---

## 🛠️ Technologies Used

| Technology | Purpose                          |
|------------|-----------------------------------|
| 🐍 Python  | Core programming language         |
| 💻 CLI     | Command-line based interaction    |

---

## 🧠 Concepts Used

- Python Lists
- Loops (`for`, `while`)
- Conditional Statements (`if`, `elif`, `else`)
- List Comprehensions
- Sorting Algorithms (built-in `sorted()`)
- Built-in Functions (`max()`, `min()`, `sum()`, `len()`)
- Exception Handling (`try`, `except`)
- String Formatting

---

## ⚙️ Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/dhyeykakadiya71-dotcom/python-project.git
   ```

2. **Navigate to the project folder**
   ```bash
   cd "python-project/python project 4"
   ```

3. **Ensure Python is installed**
   ```bash
   python --version
   ```
   > Requires Python 3.9 or higher. No external dependencies needed — uses only the Python standard library.

---

## ▶️ How to Run

Run the script using Python from your terminal:

```bash
python exam_score_analysis.py
```

Follow the on-screen prompts to:
1. Enter the number of students
2. Enter marks for each student (0–100)
3. View the generated Exam Score Analysis Report
4. Search for a specific mark in the list

---

## 🖥️ Sample Output

```
========================================
     EXAM SCORE ANALYSIS REPORT
========================================
Total Students        : 6
Highest Marks          : 98
Lowest Marks           : 32
Average Marks          : 74.5
Passed Students        : 5
Failed Students        : 1
Students Scored 100    : 0
Pass Percentage        : 83.33%

Marks (Ascending)      : [32, 60, 71, 85, 89, 98]
Marks (Descending)     : [98, 89, 85, 71, 60, 32]

Second Highest Marks   : 89
Second Lowest Marks    : 60

All Students Passed?   : No
Any Student Failed?    : Yes

Grade Distribution
-------------------
Grade A (90-100) : 1
Grade B (80-89)  : 2
Grade C (70-79)  : 1
Grade D (60-69)  : 1
Grade E (40-59)  : 0
Grade F (<40)    : 1
========================================

🔎 Enter a mark to search: 85
✅ 85 found in the marks list!
```

---

## 📂 Project Structure

```
python project 4/
│
├── exam_score_analysis.py     # Main Python program
├── README.md                  # Project documentation
└── output.png                 # Sample output screenshot
```

---

## 📸 Screenshot

![Output](output.png)

---

## 🎯 Learning Outcomes

Through this project, the following skills were practiced and strengthened:

- Writing clean, structured, and readable Python code
- Applying input validation and robust exception handling
- Performing statistical calculations using built-in functions
- Using list comprehensions for concise data processing
- Formatting console output into a professional report layout
- Implementing search functionality on a dataset

---

## 🚀 Future Improvements

- 📊 Add data visualization (charts/graphs) using `matplotlib`
- 🗃️ Store and load student records using CSV/Excel files
- 🌐 Build a GUI or web-based version using Tkinter/Flask
- 🧾 Export the generated report as a PDF
- 👥 Add support for multiple subjects per student
- 🔐 Add student name/ID tracking alongside marks

---

## 👤 Author

**Dhyey Kakadiya**

[![GitHub](https://img.shields.io/badge/GitHub-dhyeykakadiya71--dotcom-181717?style=flat-square&logo=github)](https://github.com/dhyeykakadiya71-dotcom)

---

## 🔗 Repository

<div align="center">

[![View Repository](https://img.shields.io/badge/View%20Repository-python--project-blue?style=for-the-badge&logo=github)](https://github.com/dhyeykakadiya71-dotcom/python-project/tree/main/python%20project%204)

</div>

---

## 📄 License

This project is licensed under the **MIT License** — feel free to use, modify, and distribute it with attribution.

```
MIT License

Copyright (c) 2025 Dhyey Kakadiya

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, subject to the following conditions:

The above copyright notice and this permission notice shall be included in
all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
```

---

<div align="center">

⭐ If you found this project helpful, consider giving it a star on GitHub!

Made with ❤️ and 🐍 by **Dhyey Kakadiya**

</div>
