import re
from io import BytesIO
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

# --- VALIDATION ---
EMAIL_REGEX = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]{2,}$")
PHONE_REGEX = re.compile(r"^[0-9+\-\s]{6,20}$")  # chiffres, +, -, espaces

def validate_email(email: str) -> bool:
    if not email: 
        return True  # email optionnel
    return bool(EMAIL_REGEX.match(email))

def validate_phone(phone: str) -> bool:
    if not phone:
        return True  # téléphone optionnel
    return bool(PHONE_REGEX.match(phone))

def required(value: str) -> bool:
    return bool(value and value.strip())

def error_box(st, message: str):
    st.error(f"❗ {message}")

# --- EXPORT PDF ---
def dataframe_to_pdf(df, title="Liste", filename="export.pdf"):
    buffer = BytesIO()
    c = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4

    c.setFont("Helvetica-Bold", 14)
    c.drawString(40, height - 50, title)

    c.setFont("Helvetica", 10)
    y = height - 80
    for col in df.columns:
        c.drawString(40, y, f"{col}")
        y -= 14
    y -= 6

    # lignes
    y = height - 120
    for _, row in df.iterrows():
        line = " | ".join(str(v) for v in row.values)
        c.drawString(40, y, line[:1000])  # couper si trop long
        y -= 16
        if y < 60:
            c.showPage()
            y = height - 60

    c.showPage()
    c.save()
    buffer.seek(0)
    return buffer
