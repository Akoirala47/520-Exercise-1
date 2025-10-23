import os
from markdown_it import MarkdownIt
from weasyprint import HTML

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
MD_PATH = os.path.join(BASE_DIR, "report", "final_report.md")
PDF_PATH = os.path.join(BASE_DIR, "report", "final_report.pdf")


def main() -> None:
    with open(MD_PATH, "r") as f:
        md_text = f.read()
    html = MarkdownIt().render(md_text)
    HTML(string=html, base_url=BASE_DIR).write_pdf(PDF_PATH)
    print(f"Saved PDF to {PDF_PATH}")


if __name__ == "__main__":
    main()
