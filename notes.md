Notes
Breakdown of all the dependencies of python used
1. FastAPI

To create backend APIs.
It helps the frontend send the resumes and backend process it and then return the results
FastAPI is a web framework.
Framework = tool that helps build backend systems quickly.
In my project
Used for:
Resume upload APIs
Recruiter APIs
ATS scoring APIs
Job matching APIs

2. uvicorn
Run/Host the FastAPI server
It basically runs the app and check the changes
 # Command to run the project : uvicorn app.main:app --reload

3. python-multipart
To upload the files (PDF and Documents) 
This package helps FastAPI understand uploaded files.

4. pdfplumber
To extract text from the PDFs
Used to parse resume for my project

5. python-docx
To read .docx resumes
DOCX is structured XML internally.
This library extracts:
paragraphs
text
formatting


# Theory — What are tolerances?

PDF extraction depends on:
x: distance between characters
y: spacing between lines

These parameters help reconstruct text better.

* This concept is called as Heuristic Tuning *