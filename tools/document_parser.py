from typing import List, Dict
import PyPDF2

def parse_pdfs(filepaths: List[str]) -> Dict[str, str]:
    results = {}
    for fp in filepaths:
        try:
            with open(fp, 'rb') as f:
                reader = PyPDF2.PdfReader(f)
                text = ""
                for page in reader.pages[:5]:
                    text += page.extract_text() or ""
            results[fp] = text[:5000]
        except Exception as e:
            results[fp] = f"ERROR: {e}"
    return results
