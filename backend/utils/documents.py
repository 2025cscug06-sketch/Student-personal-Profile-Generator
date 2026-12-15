from io import BytesIO

from docx import Document
from docx.shared import Pt

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    Paragraph,
    SimpleDocTemplate,
    Spacer,
)


def format_txt(text: str) -> bytes:
    return str(text).encode("utf-8")


def format_docx(
    text: str,
    document_type: str,
    logo_path: str | None = None,
) -> bytes:

    document = Document()

    if logo_path:
        try:
            document.add_picture(
                logo_path,
                width=None,
            )
        except Exception:
            pass

    title = document.add_heading(
        document_type,
        level=1,
    )

    for paragraph_text in str(text).split("\n\n"):

        paragraph = document.add_paragraph(
            paragraph_text
        )

        for run in paragraph.runs:
            run.font.size = Pt(11)

    output = BytesIO()

    document.save(output)

    return output.getvalue()


def format_pdf(
    text: str,
    document_type: str,
    logo_path: str | None = None,
) -> bytes:

    output = BytesIO()

    pdf = SimpleDocTemplate(
        output,
        pagesize=A4,
        rightMargin=50,
        leftMargin=50,
        topMargin=50,
        bottomMargin=50,
    )

    styles = getSampleStyleSheet()

    story = []

    story.append(
        Paragraph(
            document_type,
            styles["Title"],
        )
    )

    story.append(Spacer(1, 20))

    for paragraph_text in str(text).split("\n\n"):

        safe_text = (
            paragraph_text
            .replace("&", "&amp;")
            .replace("<", "&lt;")
            .replace(">", "&gt;")
            .replace("\n", "<br/>")
        )

        story.append(
            Paragraph(
                safe_text,
                styles["BodyText"],
            )
        )

        story.append(
            Spacer(1, 10)
        )

    pdf.build(story)

    return output.getvalue()