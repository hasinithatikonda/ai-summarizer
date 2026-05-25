import io
import math
from pypdf import PdfReader
import docx

def extract_text_from_txt(file_bytes) -> str:
    """
    Extracts text from TXT bytes using multiple encoding fallbacks.
    """
    encodings = ['utf-8', 'latin-1', 'cp1252', 'utf-16']
    for encoding in encodings:
        try:
            return file_bytes.decode(encoding)
        except UnicodeDecodeError:
            continue
    # Fallback to decoding with error replacement if all fail
    return file_bytes.decode('utf-8', errors='replace')

def extract_text_from_pdf(file_bytes) -> str:
    """
    Extracts text from PDF bytes using pypdf.
    """
    try:
        pdf_file = io.BytesIO(file_bytes)
        reader = PdfReader(pdf_file)
        text_parts = []
        for i, page in enumerate(reader.pages):
            page_text = page.extract_text()
            if page_text:
                text_parts.append(page_text)
        
        extracted_text = "\n\n".join(text_parts).strip()
        if not extracted_text:
            raise ValueError("No text could be extracted from the PDF. It might be scanned or image-only.")
        return extracted_text
    except Exception as e:
        raise ValueError(f"Error parsing PDF: {str(e)}")

def extract_text_from_docx(file_bytes) -> str:
    """
    Extracts text from DOCX bytes using python-docx.
    Includes text from paragraphs and tables.
    """
    try:
        docx_file = io.BytesIO(file_bytes)
        doc = docx.Document(docx_file)
        
        text_parts = []
        
        # Extract from paragraphs
        for para in doc.paragraphs:
            if para.text.strip():
                text_parts.append(para.text)
                
        # Extract from tables
        for table in doc.tables:
            for row in table.rows:
                row_text = [cell.text.strip() for cell in row.cells if cell.text.strip()]
                if row_text:
                    text_parts.append(" | ".join(row_text))
                    
        extracted_text = "\n\n".join(text_parts).strip()
        if not extracted_text:
            raise ValueError("No text could be extracted from the DOCX file.")
        return extracted_text
    except Exception as e:
        raise ValueError(f"Error parsing DOCX: {str(e)}")

def get_document_stats(text: str) -> dict:
    """
    Calculates detailed statistics for the provided text.
    """
    if not text:
        return {
            "words": 0,
            "characters": 0,
            "reading_time_mins": 0,
            "reading_time_seconds": 0,
            "sentences": 0
        }
    
    words_list = text.split()
    word_count = len(words_list)
    char_count = len(text)
    
    # Estimate sentence count using simple end-of-sentence markers
    sentences = text.count('.') + text.count('!') + text.count('?')
    sentences = max(sentences, 1) if word_count > 0 else 0
    
    # Standard reading speed is roughly 200 words per minute
    reading_time_float = word_count / 200.0
    minutes = math.floor(reading_time_float)
    seconds = round((reading_time_float - minutes) * 60)
    
    return {
        "words": word_count,
        "characters": char_count,
        "reading_time_mins": minutes,
        "reading_time_seconds": seconds,
        "sentences": sentences
    }
