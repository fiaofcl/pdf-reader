# PDF Reader with AI Study Notes & Q&A

An AI-powered PDF reader built using **Python**, **Google Gemini**, and **LangChain** that extracts text from **text-based PDF documents**, generates detailed study notes, answers questions based on the document, and saves the generated notes to a text file.

---

## About

This project is a command-line AI-powered PDF reader that leverages **Google Gemini** and **LangChain** to help users learn from PDF documents more efficiently. It extracts text from text-based PDF files, generates structured study notes, and provides an interactive question-answering experience based on the document's content. The project demonstrates the integration of Large Language Models (LLMs) with document processing to create an intelligent learning assistant.

---

## Features

- Extracts text from **text-based PDF documents**
- Generates structured study notes using Google Gemini
- Creates:
  - Headings
  - Bullet Points
  - Definitions
  - Key Concepts
  - Exam Notes with explanations
- Interactive Question & Answer mode
- Saves generated notes into a `.txt` file
- Simple command-line interface
- Lightweight and easy to customize

---

## Limitations

- This application currently supports **text-based PDF documents only**.
- PDFs containing scanned pages, handwritten notes, or images without embedded text are **not supported**.
- Since the project uses **PyPDF** for text extraction instead of Optical Character Recognition (OCR), image-based PDFs cannot be processed.
- To remain within the language model's context window, only the **first 25,000 characters** of the extracted document are sent to the model.
- Future versions can support scanned PDFs using OCR technologies such as **Tesseract OCR** or **Google Vision API**, along with Retrieval-Augmented Generation (RAG) for handling larger documents.

---

## Tech Stack

- Python
- Google Gemini API
- LangChain
- PyPDF
- Python Dotenv

---

## Project Structure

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

## Installation

### Clone the repository

```bash
git clone https://github.com/your-username/pdf-reader.git
```

### Navigate to the project directory

```bash
cd pdf-reader
```

### Install the required dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the project root.

```env
GEMINI_KEY=YOUR_GEMINI_API_KEY
```

You can generate a Gemini API key from **Google AI Studio**.

---

## Run the Project

```bash
python pdfread.py
```

---

## How It Works

### Step 1
Loads the Google Gemini model using LangChain.

### Step 2
Reads the specified PDF document using **PyPDF**.

### Step 3
Extracts text from every page of the document.

### Step 4
Combines the extracted text into a single string.

### Step 5
Sends the extracted text (up to the first **25,000 characters**) to Gemini with a prompt requesting detailed study notes.

The generated notes include:

- Headings
- Bullet Points
- Definitions
- Key Concepts
- Exam Notes with explanations

### Step 6

Displays the generated notes in the terminal and saves them to:

```text
generated_notes.txt
```

### Step 7

Starts an interactive Question & Answer session where users can ask questions related to the uploaded PDF.

Example:

```text
Question:
What is Newton's Second Law?

Answer:
Newton's Second Law states that the force acting on an object is equal to its mass multiplied by its acceleration.
```

Type

```text
exit
```

to terminate the application.

---

## Requirements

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

Install all dependencies using:

```bash
pip install -r requirements.txt
```

---

## Example Output

### Generated Study Notes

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

## Future Improvements

- Support multiple PDF documents
- Add OCR support for scanned PDFs using Tesseract OCR
- Web interface using Flask or Streamlit
- Retrieval-Augmented Generation (RAG)
- Semantic search using FAISS
- Source citations for answers
- Chat history
- Support larger documents through intelligent text chunking
- Export notes to PDF, DOCX, or Markdown
- Highlight relevant sections from the source document
- Multi-language document support

---

## License

This project is intended for learning and educational purposes.
