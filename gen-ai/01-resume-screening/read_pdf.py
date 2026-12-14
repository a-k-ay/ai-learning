from pypdf import PdfReader


def read_pdf(path):
    reader = PdfReader(path)
    text = ""
    for page in reader.pages:
        text += page.extract_text() + "\n"
    return text


if __name__ == "__main__":
    print(read_pdf("sample_resume.pdf"))