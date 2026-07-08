# 📄 Plagiarism Checker using Python & Flask

A web-based plagiarism checker that allows users to upload multiple text files and compare their similarity using **TF-IDF Vectorization** and **Cosine Similarity**. The application analyzes uploaded documents and displays similarity scores in an easy-to-read table, making it useful for educational, academic, and document comparison purposes.

---

## 🚀 Features

- Upload multiple `.txt` files simultaneously
- Compare every uploaded document with each other
- Calculate similarity using TF-IDF Vectorization
- Measure plagiarism percentage using Cosine Similarity
- Display similarity results in a clean tabular format
- Automatically sort results by highest similarity
- User-friendly web interface built with Flask
- Supports multiple document comparisons in a single upload

---

## 🛠️ Technologies Used

- Python 3
- Flask
- Scikit-learn
- HTML5
- CSS3

---

## 📂 Project Structure

```
Plagiarism-Checker/
│
├── app.py
├── requirements.txt
├── uploads/
├── static/
│   └── style.css
└── templates/
    └── index.html
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/plagiarism-checker.git
```

### 2. Navigate to the project folder

```bash
cd plagiarism-checker
```

### 3. Create a virtual environment (Optional)

**Windows**

```bash
python -m venv venv
venv\Scripts\activate
```

**Linux / macOS**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Application

Start the Flask server:

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000
```

---

## 📖 How It Works

1. Open the application in your browser.
2. Upload two or more text (`.txt`) files.
3. Click **Check Plagiarism**.
4. The application extracts text from all uploaded files.
5. Documents are converted into numerical vectors using TF-IDF.
6. Cosine Similarity is calculated for every pair of documents.
7. The similarity percentage is displayed in a results table.

---

## 📊 Sample Output

| File 1 | File 2 | Similarity |
|--------|--------|------------|
| Report1.txt | Report2.txt | 91.45% |
| Report1.txt | Report3.txt | 63.28% |
| Report2.txt | Report3.txt | 44.71% |

---

## 🧠 Algorithm

The application uses the following Natural Language Processing (NLP) techniques:

- **TF-IDF (Term Frequency – Inverse Document Frequency)**
  - Converts textual documents into numerical feature vectors based on word importance.

- **Cosine Similarity**
  - Measures the similarity between document vectors by calculating the cosine of the angle between them.

Similarity values range from:

- **0%** → Completely different documents
- **100%** → Identical documents

---

## 💡 Use Cases

- Academic assignment comparison
- Student plagiarism detection
- Duplicate content identification
- Document similarity analysis
- Research paper comparison

---

## 🔮 Future Enhancements

- Support for PDF documents
- Support for Microsoft Word (.docx)
- Highlight matching sentences
- Download similarity report as PDF
- User authentication
- Upload history
- Interactive dashboard with charts
- Database integration
- Drag-and-drop file upload
- AI-powered semantic similarity detection

---

## 👨‍💻 Author

**Ajay Pakala**

GitHub: https://github.com/ajaypakala

LinkedIn: https://www.linkedin.com/in/pakala-ajaybabu/

---

## 📄 License

This project is licensed under the MIT License.

Feel free to use, modify, and distribute this project for educational and personal purposes.