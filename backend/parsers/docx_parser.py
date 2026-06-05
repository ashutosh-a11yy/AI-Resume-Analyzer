from docx import Document

class DOCXParser:
    @staticmethod
    def extract_text(docx_path):
        text = ""
        try:
            doc = Document(docx_path)
            for para in doc.paragraphs:
                if para.text.strip():
                    text += para.text + "\n"
            for table in doc.tables:
                for row in table.rows:
                    for cell in row.cells:
                        if cell.text.strip():
                            text += cell.text + "\n"
            return text
        except Exception as e:
            print(f"Error reading DOCX: {e}")
            return ""