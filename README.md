# 📄 PDF Reader with AI Study Notes & Q&A

An AI-powered PDF reader built using **Python**, **Google Gemini**, and **LangChain** that can:

- 📖 Read any PDF document
- 📝 Generate detailed study notes
- ❓ Answer questions based on the document
- 💾 Save generated notes to a text file

---

## 🚀 Features

- Extracts text from PDF files
- Generates structured study notes using Gemini
- Creates:
  - Headings
  - Bullet Points
  - Definitions
  - Key Concepts
  - Exam Notes
- Interactive Question & Answer mode
- Saves notes into a `.txt` file

---

## 🛠 Tech Stack

- Python
- Google Gemini API
- LangChain
- PyPDF
- dotenv

---

## 📂 Project Structure

```text
pdf-reader/
│
├── pdfread.py
├── PhysicsTheoryReport.pdf
├── generated_notes.txt
├── pdf_reader_conversation_summary.pdf
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 📦 Installation

Clone the repository

```bash
git clone https://github.com/your-username/pdf-reader.git
```

Move into the project

```bash
cd pdf-reader
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root.

```env
GEMINI_KEY=YOUR_GEMINI_API_KEY
```

You can generate a Gemini API key from Google AI Studio.

---

## ▶️ Run the Project

```bash
python pdfread.py
```

---

## 🧠 How It Works

### Step 1
Loads the Gemini model using LangChain.

### Step 2
Reads the PDF using PyPDF.

### Step 3
Extracts text from every page.

### Step 4
Sends the extracted text to Gemini to generate detailed study notes with:
- Headings
- Bullet points
- Definitions
- Key concepts
- Exam notes

### Step 5
Displays the generated notes and saves them as:

```text
generated_notes.txt
```

### Step 6
Starts an interactive Question & Answer session where users can ask questions based on the PDF.

Example:

```text
Question:
What is Newton's Second Law?

Answer:
Newton's Second Law states that...
```

Type

```text
exit
```

to end the program.

---

## 📚 Requirements

```
langchain
langchain-community
langchain-google-genai
langchain-text-splitters
langchain-groq
faiss-cpu
pymupdf
python-dotenv
pypdf
```

Install using:

```bash
pip install -r requirements.txt
```

---

## 📸 Example Output

### Generated Notes

```text
Chapter 1

Definition
• ...

Key Concepts
• ...

Exam Notes
• ...
```

### Question Answering

```text
Question:
Explain kinetic energy.

Answer:
Kinetic energy is the energy possessed by an object due to its motion...
```

---

## 🔮 Future Improvements

- Support multiple PDF files
- Web interface using Flask or Streamlit
- Retrieval-Augmented Generation (RAG)
- Semantic search using FAISS
- Source citations for answers
- Chat history
- Support for larger documents through text chunking

---

## 📄 License

This project is intended for learning and educational purposes.

---

⭐ If you found this project useful, consider giving it a star!
