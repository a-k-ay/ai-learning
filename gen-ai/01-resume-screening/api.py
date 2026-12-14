from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from pydantic import ValidationError
from pypdf.errors import PyPdfError

from evaluate import evaluate
from extract_job import extract_job
from extract_resume import extract_resume
from read_pdf import read_pdf

app = FastAPI()


@app.post("/screen")
def screen(resume: UploadFile = File(...), job_description: str = Form(...)):
    try:
        resume_text = read_pdf(resume.file)
        candidate = extract_resume(resume_text)
        job = extract_job(job_description)
        return evaluate(candidate, job)
    except PyPdfError:
        raise HTTPException(status_code=400, detail="That file is not a readable PDF.")
    except ValidationError:
        raise HTTPException(status_code=502, detail="The AI reply was not valid. Try again.")
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))
    except RuntimeError as error:
        raise HTTPException(status_code=503, detail=str(error))