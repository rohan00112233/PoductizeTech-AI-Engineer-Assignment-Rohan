# 📌 ProductizeTech AI Engineer Assignment – Rohan Ramesh Shinde

### Tasks: RGB–Thermal Alignment • Change Detection • GLR Automation Pipeline

This repository contains all three tasks completed as part of the **AI Engineer (Computer Vision, NLP & GenAI)** hiring assignment for **ProductizeTech**.

---

## 📁 Repository Structure

```
ProductizeTech_AI_Assignment_Rohan_Shinde/
│
├── Task_1/
│   ├── input-images/
│   ├── sample-output/
│   ├── task_1_output/
│   └── task_1_code.py
│
├── Task_2/
│   ├── input-images/
│   ├── task_2_output/
│   └── task_2_code.py
│
├── Task_3/
│   ├── task_3_code.py
│   ├── Filled_GLR_Report.docx
│   └── ProductizeTech-Task-3.mkv
│
└── README.md
```

---

# ✅ **Task 1 – RGB–Thermal Image Overlay Algorithm**

### 🎯 Objective

Align thermal images with corresponding RGB images and generate adjusted thermal overlays.

### 🧠 Approach

* Loaded thermal (`XXXX_T.jpg`) & RGB (`XXXX_Z.jpg`) pairs.
* Converted both to grayscale for feature matching.
* Detected keypoints using ORB.
* Computed homography for alignment.
* Warped thermal image onto the RGB frame.
* Exported aligned thermal images as `XXXX_AT.jpg`.

### 🔧 Libraries Used

`OpenCV`, `NumPy`, `os`, `glob`

### 📂 Output Format

```
task_1_output/
   ├── XXXX_Z.jpg   (RGB input)
   └── XXXX_AT.jpg  (Aligned thermal output)
```

---

# ✅ **Task 2 – Change Detection Algorithm**

### 🎯 Objective

Detect changes between aligned `before` and `after` images.

### 🧠 Approach

* Loaded image pairs:

  * Before → `X.jpg`
  * After → `X~2.jpg`
* Performed absolute difference.
* Applied thresholding + morphological operations.
* Found contours of missing/changed regions.
* Drew bounding boxes on output image.
* Saved as `X~3.jpg`.

### 🔧 Libraries

`OpenCV`, `NumPy`, `os`

### 📂 Output Format

```
task_2_output/
   ├── X.jpg     (Before)
   └── X~3.jpg   (Annotated After)
```

---

# ✅ **Task 3 – GLR Automation Pipeline using Streamlit + Gemini API**

### 🎯 Objective

Automate insurance **General Loss Report (GLR)** document filling using:

* LLM (Google Gemini API)
* Streamlit UI
* DOCX Template
* PDF Photo Reports

### 🧠 Pipeline Workflow

1. Upload `.docx` template (insurance form).
2. Upload multiple `.pdf` photo reports.
3. Extract text from PDF using `PyMuPDF`.
4. Extract placeholders from template using regex.
5. Pass extracted text → Gemini API → get structured output.
6. Auto-fill the DOCX template.
7. Download final GLR report.

### 🔧 Libraries

`streamlit`, `google-generativeai`, `python-docx`, `PyMuPDF`

### 🎥 Demo Video

`ProductizeTech-Task-3.mkv` contains the full working demo (per assignment requirement).

### 📂 Output Example

```
Task_3/
   ├── Filled_GLR_Report.docx
   ├── task_3_code.py
   └── ProductizeTech-Task-3.mkv
```

---

# 🚀 How to Run Each Task

### ▶ Task 1

```bash
python task_1_code.py
```

### ▶ Task 2

```bash
python task_2_code.py
```

### ▶ Task 3 (Streamlit App)

```bash
streamlit run task_3_code.py
```

---

# 🛠️ Technologies Used

| Category            | Tools                |
| ------------------- | -------------------- |
| Computer Vision     | OpenCV, NumPy        |
| NLP & LLM           | Google Gemini API    |
| Backend/UI          | Python, Streamlit    |
| Document Processing | python-docx, PyMuPDF |
| Version Control     | Git & GitHub         |

---

# 👨‍💻 Author

**Rohan Ramesh Shinde**
M.Tech Computer Engineering
LinkedIn: [Click Here](https://linkedin.com/in/rohan-shinde-42649222a)
GitHub: [Click Here](https://github.com/rohan00112233)

---

# ⭐ Final Notes

All tasks follow the **official submission structure**, include **clean, readable code**, and are fully reproducible.
This project demonstrates my skills in **Computer Vision**, **NLP**, **LLM Integration**, and **Full-Stack Python App Development**.
