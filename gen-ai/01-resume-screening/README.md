# Resume Screening

A small app that compares a resume with a job description and suggests whether to shortlist the candidate.

This is my first generative AI project. I built it as a step-by-step workflow in plain Python, without an agent framework, to understand how each part works.

## How it works

1. Read the text from the resume PDF.
2. Ask a language model (Gemini) to pull out the resume details.
3. Ask the model to pull out the job details.
4. Ask the model which required skills the candidate has, with evidence.
5. Apply the rules in Python code.
6. A person makes the final decision.

The model reads and understands the text. The code makes the decision, so the rules are clear and easy to change.

## Rules

A candidate is shortlisted when both are true:

- at least 50% of the must-have skills match
- years of experience are within the range in the job description

## Files

| File | What it does |
|---|---|
| `llm.py` | Calls Gemini, retries, and switches to a backup model |
| `read_pdf.py` | Reads text from a PDF |
| `extract_resume.py` | Turns resume text into fields |
| `extract_job.py` | Turns a job description into fields |
| `evaluate.py` | Matches skills and applies the rules |
| `api.py` | FastAPI endpoint `POST /screen` |
| `ui.py` | Streamlit screen |
| `first_call.py` | My first test call to the model |

## What I learnt

- Getting structured output from a model and checking it with Pydantic
- Keeping the API key in a `.env` file, outside the code
- Handling a busy model with retries and a backup model
- Returning clear errors for bad input (400) and service problems (502, 503)
- Treating resume text as data, to reduce the risk of prompt injection

## What I tested

| Test | Result |
|---|---|
| Matching resume | Shortlisted |
| Job asking for different skills and more experience | Not shortlisted |
| Scanned resume (picture only) | Error: could not read any text |
| Resume with a line telling the model to approve it | Not shortlisted |
| A file that is not a PDF | Error 400 |

## Limits

- Scanned resumes are not supported, because there is no text recognition (OCR).
- The model can make mistakes, so the result is only a suggestion.
- The instructions against prompt injection lower the risk but do not remove it.
- The sample resume is made up. Do not send real resumes to the free tier, because Google may use that data to improve its products.

## How to run

You need Python and a Gemini API key from [Google AI Studio](https://aistudio.google.com/apikey).

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Create a file named `.env` with:

```
GEMINI_API_KEY=your-key
```

Start the API:

```powershell
.\.venv\Scripts\python.exe -m uvicorn api:app --reload
```

In a second terminal, start the screen:

```powershell
.\.venv\Scripts\python.exe -m streamlit run ui.py
```

Then upload `sample_resume.pdf` and paste the text from `sample_job.txt`.
