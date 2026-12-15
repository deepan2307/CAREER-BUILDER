"""Resume PDF extraction and structured resume draft builders."""

import re

try:
    from pypdf import PdfReader
except ImportError:
    PdfReader = None


def extract_pdf(uploaded_file) -> str:
    """Extract plain text from an uploaded PDF file."""
    if PdfReader is None:
        raise RuntimeError(
            "pypdf is missing. Install it using "
            "python -m pip install pypdf"
        )

    reader = PdfReader(uploaded_file)
    text = [page.extract_text() or "" for page in reader.pages]
    return "\n".join(text)


def build_improved_resume(
    resume_text: str,
    candidate_name: str = "",
    target_role: str = "",
) -> str:
    """Create a structured draft using only information in the source resume."""
    raw = (resume_text or "").strip()
    lines = [line.strip() for line in raw.splitlines() if line.strip()]

    heading_aliases = {
        "PROFESSIONAL SUMMARY": [
            "summary",
            "professional summary",
            "profile",
            "objective",
            "career objective",
        ],
        "EDUCATION": [
            "education",
            "academic background",
            "qualification",
            "qualifications",
        ],
        "TECHNICAL SKILLS": [
            "skills",
            "technical skills",
            "key skills",
            "core skills",
            "skill set",
        ],
        "PROJECTS": [
            "projects",
            "academic projects",
            "personal projects",
        ],
        "INTERNSHIP / EXPERIENCE": [
            "experience",
            "work experience",
            "internship",
            "internships",
            "employment",
        ],
        "CERTIFICATIONS & ACHIEVEMENTS": [
            "certifications",
            "certificates",
            "achievements",
            "awards",
            "courses",
        ],
    }

    sections = {heading: [] for heading in heading_aliases}
    other_lines = []
    current_section = None

    for line in lines:
        cleaned = re.sub(r"[:|]+$", "", line).strip().lower()
        matched_heading = None

        for heading, aliases in heading_aliases.items():
            if cleaned in aliases:
                matched_heading = heading
                break

        if matched_heading:
            current_section = matched_heading
            continue

        if current_section:
            sections[current_section].append(line)
        else:
            other_lines.append(line)

    email_match = re.search(r"[\w.+-]+@[\w-]+\.[\w.-]+", raw)
    phone_match = re.search(r"(?<!\d)(?:\+?91[- ]?)?[6-9]\d{9}(?!\d)", raw)

    output = [
        candidate_name.strip().upper()
        if candidate_name.strip()
        else "[YOUR FULL NAME]"
    ]
    if target_role.strip():
        output.append(target_role.strip().upper())

    contact_parts = []
    if email_match:
        contact_parts.append(email_match.group(0))
    if phone_match:
        contact_parts.append(phone_match.group(0))
    if contact_parts:
        output.append(" | ".join(contact_parts))

    output.append("\nPROFESSIONAL SUMMARY")
    if sections["PROFESSIONAL SUMMARY"]:
        output.extend(sections["PROFESSIONAL SUMMARY"])
    else:
        output.append(
            "[Add a short summary describing your career goal and strongest genuine skills.]"
        )

    prompts = {
        "EDUCATION": "[Add your degree, institution, and graduation year.]",
        "TECHNICAL SKILLS": "[Add only the technical skills you actually know.]",
        "PROJECTS": "[Add project names, tools used, and your contribution.]",
        "INTERNSHIP / EXPERIENCE": "[Add genuine internship or work experience, if any.]",
        "CERTIFICATIONS & ACHIEVEMENTS": "[Add completed certifications or achievements, if any.]",
    }

    for heading in [
        "EDUCATION",
        "TECHNICAL SKILLS",
        "PROJECTS",
        "INTERNSHIP / EXPERIENCE",
        "CERTIFICATIONS & ACHIEVEMENTS",
    ]:
        output.append("\n" + heading)
        if sections[heading]:
            output.extend(sections[heading])
        else:
            output.append(prompts[heading])

    if other_lines:
        output.append("\nADDITIONAL DETAILS FROM ORIGINAL RESUME")
        output.extend(other_lines)

    output.append(
        "\n\nREVIEW NOTE: This draft is organized from your original resume text. "
        "Replace bracketed prompts with your real details and verify every statement before applying."
    )
    return "\n".join(output)


def build_manual_resume(
    name: str,
    email: str,
    phone: str,
    location: str,
    linkedin: str,
    summary: str,
    degree: str,
    college: str,
    year: str,
    skills: str,
    projects: str,
    experience: str,
    certifications: str,
) -> str:
    """Assemble a formatted plain-text resume draft from builder form fields."""
    sections = [name.upper() if name else "YOUR NAME"]

    contact = " | ".join(
        value for value in [email, phone, location, linkedin] if value
    )
    if contact:
        sections.append(contact)

    education_block = "\n".join(
        value for value in [degree, college, year] if value
    )

    data = [
        ("PROFESSIONAL SUMMARY", summary),
        ("EDUCATION", education_block),
        ("TECHNICAL SKILLS", skills),
        ("PROJECTS", projects),
        ("INTERNSHIP / EXPERIENCE", experience),
        ("CERTIFICATIONS & ACHIEVEMENTS", certifications),
    ]

    for heading, content in data:
        if content.strip():
            sections.append("\n" + heading)
            sections.append(content.strip())

    return "\n".join(sections)
