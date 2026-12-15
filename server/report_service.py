"""PDF report generation service."""

import io

try:
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.units import mm
    from reportlab.pdfgen import canvas
except ImportError:
    canvas = None
    A4 = None
    mm = None


def create_pdf_report(result: dict, name: str, role: str) -> bytes | None:
    """Generate a PDF summary report for an ATS resume analysis result."""
    if canvas is None:
        return None

    buffer = io.BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4

    pdf.setFillColorRGB(0.08, 0.07, 0.18)
    pdf.rect(0, height - 42 * mm, width, 42 * mm, fill=1, stroke=0)

    pdf.setFillColorRGB(1, 1, 1)
    pdf.setFont("Helvetica-Bold", 22)
    pdf.drawString(18 * mm, height - 24 * mm, "CAREER BUILDER")

    pdf.setFont("Helvetica", 10)
    pdf.drawString(18 * mm, height - 32 * mm, "RESUME ANALYSIS REPORT")

    y = height - 57 * mm
    pdf.setFillColorRGB(0.12, 0.13, 0.20)
    pdf.setFont("Helvetica-Bold", 15)
    pdf.drawString(18 * mm, y, (name or "Candidate")[:60])

    y -= 8 * mm
    pdf.setFont("Helvetica", 10)
    pdf.drawString(18 * mm, y, "Target role: " + (role or "Not specified")[:70])

    y -= 15 * mm
    pdf.setFont("Helvetica-Bold", 28)
    pdf.drawString(18 * mm, y, f"{result['score']}/100")

    y -= 16 * mm
    sections = [
        (
            "SECTION CHECKS",
            [
                f"{k}: {'Found' if v else 'Not detected'}"
                for k, v in result["checks"].items()
            ],
        ),
        ("STRENGTHS", result["strengths"]),
        ("IMPROVEMENT AREAS", result["improvements"]),
        ("MATCHED KEYWORDS", result["matched"][:20]),
        ("MISSING KEYWORDS", result["missing"][:20]),
    ]

    for heading, items in sections:
        if y < 35 * mm:
            pdf.showPage()
            y = height - 20 * mm

        pdf.setFont("Helvetica-Bold", 11)
        pdf.drawString(18 * mm, y, heading)
        y -= 7 * mm
        pdf.setFont("Helvetica", 9)

        for item in items:
            if y < 20 * mm:
                pdf.showPage()
                y = height - 20 * mm
                pdf.setFont("Helvetica", 9)

            safe_text = str(item).encode("latin-1", "replace").decode("latin-1")
            pdf.drawString(21 * mm, y, ("- " + safe_text)[:115])
            y -= 5 * mm

        y -= 5 * mm

    pdf.save()
    buffer.seek(0)
    return buffer.getvalue()
