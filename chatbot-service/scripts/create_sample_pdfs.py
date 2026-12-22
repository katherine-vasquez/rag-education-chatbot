"""Creates the sample PDFs. The school and all of its details are fictional.

Requires reportlab: pip install reportlab
"""

from pathlib import Path

from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate

OUTPUT = Path(__file__).resolve().parents[1] / "backend" / "data" / "pdfs"

DOCUMENTS = {
    "enrollment-guide.pdf": (
        "Bright Harbor Preschool - Enrollment Guide",
        [
            ("AGE GROUPS", "Bright Harbor Preschool has three age groups. Seedlings is for children aged 2. Explorers is for children aged 3. Navigators is for children aged 4 and 5."),
            ("TUITION AND FEES", "Monthly tuition is $620 for Seedlings, $580 for Explorers, and $540 for Navigators. A registration fee of $150 is paid once a year. Families with two or more children receive a 10% discount on the tuition of the second child."),
            ("ENROLLMENT DATES", "Enrollment for returning families opens on March 2. Enrollment for new families opens on March 16 and closes on April 30. The school year starts on September 1."),
            ("REQUIRED DOCUMENTS", "To enroll a child, bring a birth certificate, an immunization record, proof of address, and two emergency contacts."),
            ("SCHOOL HOURS", "Classes run Monday to Friday from 8:30 AM to 12:30 PM. Doors open at 8:15 AM. The office is open until 4:00 PM."),
        ],
    ),
    "family-handbook.pdf": (
        "Bright Harbor Preschool - Family Handbook",
        [
            ("EXTENDED CARE PROGRAM", "The extended care program looks after children after class, from 12:30 PM to 5:30 PM. It includes rest time, outdoor play, and creative activities. It costs $240 per month, or $12 per hour for occasional use. Occasional use must be booked one day in advance."),
            ("MEALS AND SNACKS", "The school provides a morning snack. Families of children in extended care send a packed lunch. The school is nut-free, so please do not send food that contains nuts."),
            ("HEALTH AND SICK DAYS", "Children with a fever must stay home until they have been free of fever for 24 hours. Staff can give medicine only with a signed form from a parent and a doctor's note."),
            ("PICK-UP POLICY", "Only adults on the authorized list can pick up a child, and they must show photo identification. After a 10-minute grace period, late pick-up costs $5 for every 15 minutes."),
            ("CLOTHING", "Children do not wear a uniform. Send comfortable clothes, closed shoes, and a labeled change of clothes."),
        ],
    ),
}


def main():
    OUTPUT.mkdir(parents=True, exist_ok=True)
    styles = getSampleStyleSheet()

    for filename, (title, sections) in DOCUMENTS.items():
        content = [
            Paragraph(title, styles["Title"]),
            Paragraph("Sample document. This school is fictional.", styles["Italic"]),
        ]
        for heading, text in sections:
            content.append(Paragraph(heading, styles["Heading2"]))
            content.append(Paragraph(text, styles["BodyText"]))

        document = SimpleDocTemplate(str(OUTPUT / filename), pagesize=letter, title=title, invariant=1)
        document.build(content)
        print(f"Created {filename}")


if __name__ == "__main__":
    main()
