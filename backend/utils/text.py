import html
import re


def safe_filename(name: str) -> str:
    name = str(name).strip()
    name = re.sub(r'[<>:"/\\|?*]+', "_", name)
    name = re.sub(r"\s+", "_", name)

    return name or "legal_document"


def text_to_html(text: str) -> str:
    escaped = html.escape(str(text))

    paragraphs = escaped.split("\n\n")

    return "".join(
        f"<p>{paragraph.replace(chr(10), '<br>')}</p>"
        for paragraph in paragraphs
    )