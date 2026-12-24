# /// script
# requires-python = ">=3.10"
# dependencies = ["playwright==1.66.1", "pypdf==7.4.2"]
# ///
"""Render the local Jekyll portfolio and validate it before replacing the download."""

import argparse
from io import BytesIO
from pathlib import Path
from urllib.parse import urlsplit

from playwright.sync_api import sync_playwright
from pypdf import PdfReader


def verify(data, expected_links):
    pdf = PdfReader(BytesIO(data))
    sections = [
        ("Research statement", "IndoRad-VQA", "BERTScore", "Dataset"),
        ("WMT26:", "KomdigiUB:", "KomdigiUB-8B-Instruct-PRD2"),
        ("Research methods", "Research notes", "PROPOSED STUDY", "Selected publications", "Contact"),
    ]
    if len(pdf.pages) != len(sections):
        raise ValueError(f"Expected three pages, got {len(pdf.pages)}. Check page breaks.")

    links = set()
    for number, (sheet, headings) in enumerate(zip(pdf.pages, sections), 1):
        box = sheet.mediabox
        if abs(float(box.width) - 595) > 1 or abs(float(box.height) - 842) > 1:
            raise ValueError(f"Page {number} is not portrait A4")
        text = " ".join(sheet.extract_text().split())
        for heading in headings:
            if heading not in text:
                raise ValueError(f"Missing {heading!r} on page {number}")
        if any(item in text for item in ("localhost", "127.0.0.1", "Download PDF", "Save as PDF")):
            raise ValueError(f"Local URL or screen controls on page {number}")
        for ref in sheet.get("/Annots", []):
            action = ref.get_object().get("/A")
            if action and "/URI" in action:
                links.add(action["/URI"])

    for link in links:
        url = urlsplit(link)
        if url.scheme != "mailto" and (url.scheme != "https" or not url.hostname
                                      or url.hostname in {"localhost", "127.0.0.1", "::1"}):
            raise ValueError(f"Unexpected PDF link: {link}")
    if links != expected_links:
        raise ValueError(f"PDF and print links differ: {links ^ expected_links}")
    print(f"Verified three searchable A4 pages and {len(links)} distinct link destinations.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=4000, help="Local Jekyll port")
    parser.add_argument("--chromium", help="Path to an existing Chromium executable")
    args = parser.parse_args()
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(executable_path=args.chromium)
        page = browser.new_page()
        page.goto(f"http://127.0.0.1:{args.port}/research/")
        download = page.locator("main a[download]").get_attribute("href")
        page.emulate_media(media="print")
        page.evaluate("document.fonts.ready")
        links = page.locator("main a:visible").evaluate_all("items => items.map(a => a.href)")
        data = page.pdf(prefer_css_page_size=True, tagged=True, outline=True)
        browser.close()

    verify(data, set(links))
    output = Path(__file__).resolve().parents[1] / "files" / Path(download).name
    output.parent.mkdir(exist_ok=True)
    output.write_bytes(data)
    print(f"Saved {output}")


if __name__ == "__main__":
    main()
