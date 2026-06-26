from dotenv import load_dotenv
from pypdf import PdfReader
from langchain_google_genai import ChatGoogleGenerativeAI
import os

load_dotenv()

#creates an llm object 
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=os.getenv("GEMINI_KEY")
)

#stores the name of the pdf
PDF_FILE = "pdf_reader_conversation_summary.pdf"

#it reads the files rather it loads the pdf in this 
reader = PdfReader(PDF_FILE)

#creates an empty string 
text = ""

#it extracts the content from the  pdf
for page in reader.pages: # reads a page one by one 
    page_text = page.extract_text() # it stores the content in this variable
    if page_text:# if it is not empty then :
        text += page_text + "\n" # concatenates the string ;adds the recent text in the previous string

if not text.strip(): # if there is nothing in the pdf file :
    print("No text found in PDF") # print that there is no text in the pdf file
    exit() # exits the program 

#giving the prompt for the actions to take place
notes_prompt = f"""
Create detailed study notes from the document.

Use:
- Headings
- Bullet points
- Definitions
- Key concepts
- Exam notes(with proper explanation)

DOCUMENT:

{text[:25000]}
"""
# 25000 means it takes these many chars first 25000 characters only; it prevents sending huge documents 

notes = llm.invoke(notes_prompt).content # to generate notes

print("\n===== NOTES =====\n")
print(notes) # print the notes

with open( # writes this file into a txt file 
    "generated_notes.txt",
    "w",
    encoding="utf-8"
) as f:# file handler:file object
    f.write(notes)

while True: # keep asking the question
    question = input("\nQuestion (exit to quit): ")

    if question.lower() == "exit": # exit condition
        break

    prompt = f"""
Answer using the document below.

DOCUMENT:
{text[:25000]}

QUESTION:
{question}
"""

    answer = llm.invoke(prompt).content # gives an answer back

    print("\nAnswer:\n")
    print(answer)# print ; give the answer in the output 
