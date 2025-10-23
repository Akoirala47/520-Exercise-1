import os
from markdown_it import MarkdownIt

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
MD_PATH = os.path.join(BASE_DIR, "report", "final_report.md")
HTML_PATH = os.path.join(BASE_DIR, "report", "final_report.html")

STYLE = """
<style>
  body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, 'Helvetica Neue', Arial, sans-serif; line-height: 1.5; max-width: 900px; margin: 40px auto; padding: 0 16px; }
  h1, h2, h3 { margin-top: 1.6em; }
  table { border-collapse: collapse; width: 100%; margin: 1em 0; }
  th, td { border: 1px solid #ddd; padding: 8px; }
  code, pre { background: #f6f8fa; }
  pre { padding: 12px; overflow: auto; }
</style>
"""


def main() -> None:
    with open(MD_PATH, "r") as f:
        md_text = f.read()
    html_body = MarkdownIt().render(md_text)
    html = f"<html><head><meta charset='utf-8'>{STYLE}</head><body>{html_body}</body></html>"
    with open(HTML_PATH, "w") as f:
        f.write(html)
    print(f"Saved HTML to {HTML_PATH}")


if __name__ == "__main__":
    main()
