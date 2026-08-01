from pathlib import Path
from docx import Document

try:
    from reportlab.lib.pagesizes import letter
    from reportlab.pdfgen.canvas import Canvas
except ImportError:
    Canvas = None


def export_txt(path, title, content):
    output_path = Path(path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open('w', encoding='utf-8') as file:
        file.write(title + '\n' + ('=' * len(title)) + '\n\n')
        file.write(content)
    return str(output_path)


def export_docx(path, title, content):
    output_path = Path(path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    document = Document()
    document.add_heading(title, level=0)
    for paragraph in content.split('\n\n'):
        document.add_paragraph(paragraph.strip())
    document.save(output_path)
    return str(output_path)


def export_pdf(path, title, content):
    output_path = Path(path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    if Canvas is None:
        raise ImportError('reportlab is required for PDF export.')

    canvas = Canvas(str(output_path), pagesize=letter)
    width, height = letter
    canvas.setFont('Helvetica-Bold', 16)
    canvas.drawString(72, height - 72, title)
    canvas.setFont('Helvetica', 11)
    y = height - 100
    lines = content.splitlines()
    for paragraph in lines:
        if y < 72:
            canvas.showPage()
            y = height - 72
            canvas.setFont('Helvetica', 11)
        canvas.drawString(72, y, paragraph)
        y -= 16
    canvas.save()
    return str(output_path)


def export_project(path, title, content, file_type='docx'):
    if file_type.lower() == 'txt':
        return export_txt(path, title, content)
    if file_type.lower() == 'pdf':
        return export_pdf(path, title, content)
    return export_docx(path, title, content)

