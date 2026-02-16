Ultimate Email & Document Automation Suite

Author: Luis Fernando Agamez – Software Engineer

LinkedIn: https://www.linkedin.com/in/luis-fernando-agamez-44383b267/

Portfolio: https://darkblade1995.github.io/mi-portafolio/

YouTube: https://www.youtube.com/@ProgramandoconLucho

License: MIT License


🔹 Description

Ultimate Email & Document Automation Suite is an all-in-one Python solution for email handling, OCR, PDF/Word processing, and report generation.

With this project, you can:

Send automated emails with dynamic HTML templates and PDF attachments.

Read and classify incoming emails automatically (urgent, invoice, meeting, order, normal).

Process PDF and Word invoices to extract key information.

Generate professional PDF reports dynamically using user data.

Perform batch OCR on scanned PDFs to make them searchable.

Automate tasks like sending weekly reports with scheduling.

This suite is perfect for professionals, small businesses, or anyone looking to streamline document and email workflows.

🔹 Features
1️⃣ Email Automation

Send HTML emails using Jinja2 templates.

Generate and attach PDF reports dynamically.

Configurable SMTP settings via config.json.

2️⃣ Email Reading & Classification

Connect to Gmail using IMAP.

Extract sender, subject, and date from emails.

Automatically classify emails: urgent, invoice, meeting, order, normal.

3️⃣ Document Processing

Extract key fields from PDF and Word invoices.

Generate summary Word reports for processed documents.

4️⃣ OCR Automation

Batch process scanned PDFs using OCRmyPDF.

Support for multiple languages and deskew correction.

Parallel processing for faster performance.

5️⃣ Task Scheduling

Automate recurring tasks like sending weekly reports.

Fully configurable using Python schedule library.

🔹 Installation

Clone the repository:

git clone https://github.com/darkblade1995/ultimate-email-automation.git
cd ultimate-email-automation


Install dependencies:

pip install -r requirements.txt


Configure config.json with your email credentials:

{
    "username": "your_email@gmail.com",
    "password": "your_password",
    "smtp_server": "smtp.gmail.com",
    "smtp_port": 587,
    "from_email": "your_email@gmail.com"
}


⚠️ If using Gmail with 2FA, use an App Password.

🔹 Usage Examples
Send a PDF Report via Email
python send_email_pdf.py

Send a Simple HTML Email
python send_email_html.py

Read & Classify Incoming Emails
python read_email_inbox.py

Process Invoices in a Folder
python process_invoices.py

Batch OCR for Scanned PDFs
python ocr_batch.py --entrada /path/to/pdfs --output /path/to/output --language spa

Schedule Weekly Reports
python scheduled_reports.py

🔹 Project Structure
ultimate-email-automation/
│
├── send_email_html.py        # Send HTML emails
├── send_email_pdf.py         # Send PDF reports
├── read_email_inbox.py       # Read and classify emails
├── process_invoices.py       # Process PDF/Word invoices
├── ocr_batch.py              # OCR scanned PDFs
├── scheduled_reports.py      # Automate scheduled emails
├── templates/                # Jinja2 HTML templates
├── factura/                  # Sample invoices
├── config.json               # Configuration for email & SMTP
└── requirements.txt          # Python dependencies