# Makes the PDFs from the Markdown files. Needs: pip install markdown, and Chrome or Edge.
#
#   python Documentation/build_pdfs.py      (from the Project folder)

import os, subprocess, tempfile
import markdown

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ["Documentation/Project_Documentation.md", "Milestone_5/Thaqi_Adhurim_Milestone5.md"]
BROWSERS = [r"C:\Program Files\Google\Chrome\Application\chrome.exe", r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
            "/usr/bin/google-chrome", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"]
font = "file:///" + os.path.join(ROOT, "docs", "fonts").replace("\\", "/").replace(" ", "%20")
CSS = f"""@font-face{{font-family:A;src:url('{font}/atkinson-400.woff2')}}@font-face{{font-family:A;font-weight:700;src:url('{font}/atkinson-700.woff2')}}
@page{{size:A4;margin:18mm 17mm 18mm}}body{{font:10.6pt/1.5 A,'Segoe UI',sans-serif;color:#16213a;margin:0}}
h1{{font-size:23pt;line-height:1.15;margin:0 0 6pt}}h2{{font-size:15.5pt;margin:20pt 0 6pt;break-after:avoid}}h3{{font-size:12pt;margin:13pt 0 4pt;break-after:avoid}}
p{{margin:0 0 7pt}}hr{{border:0;border-top:1px solid #cdd6e4;margin:14pt 0}}table{{border-collapse:collapse;width:100%;font-size:9.4pt;margin:6pt 0 10pt}}
th,td{{border:1px solid #cdd6e4;padding:4pt 6pt;text-align:left;vertical-align:top}}th{{background:#eef2f8}}tr{{break-inside:avoid}}thead tr:has(th:empty:first-child:last-child){{display:none}}
code{{font-family:Consolas,monospace;font-size:.9em;background:#f2f5fa;padding:0 2pt;overflow-wrap:anywhere}}pre{{background:#f2f5fa;padding:8pt;white-space:pre-wrap}}
blockquote{{margin:8pt 0;padding:2pt 12pt;border-left:4px solid #1f3fbf;font-weight:700}}blockquote p{{margin:4pt 0}}ul,ol{{margin:0 0 8pt;padding-left:18pt}}li{{margin:2pt 0}}
a{{color:#1f3fbf;overflow-wrap:anywhere}}.fig{{margin:10pt 0;break-inside:avoid}}.fig svg{{width:100%;height:auto;font-family:A,sans-serif}}"""

browser = next((b for b in BROWSERS if os.path.exists(b)), None)
if not browser:
    raise SystemExit("Chrome or Edge not found.")
for f in FILES:
    src = open(os.path.join(ROOT, f), encoding="utf-8").read()
    html = (f"<!doctype html><html lang=en><meta charset=utf-8><title>{src.splitlines()[0].lstrip('# ')}</title><style>{CSS}</style>"
            + markdown.markdown(src, extensions=["tables", "fenced_code", "sane_lists", "md_in_html"]))
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as d:
        page = os.path.join(d, "page.html")
        open(page, "w", encoding="utf-8").write(html)
        out = os.path.join(ROOT, f[:-3] + ".pdf")
        subprocess.run([browser, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--allow-file-access-from-files",
                        f"--user-data-dir={os.path.join(d, 'profile')}", f"--print-to-pdf={out}", "file:///" + page.replace("\\", "/")],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
    print(out, os.path.getsize(out) // 1024, "KB")
