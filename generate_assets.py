from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

root = Path(__file__).resolve().parent
static_dir = root / 'backend' / 'static'
cert_dir = static_dir / 'certificates'
cert_dir.mkdir(parents=True, exist_ok=True)

img = Image.new('RGB', (900, 600), '#10151d')
draw = ImageDraw.Draw(img)

# Border and background decoration
for i in range(4):
    draw.rectangle([i, i, 899-i, 599-i], outline=(62, 238, 195), width=2)
for y in range(20, 580, 40):
    draw.line([(20, y), (880, y)], fill=(33, 47, 58), width=1)

try:
    font_big = ImageFont.truetype('arial.ttf', 34)
    font_med = ImageFont.truetype('arial.ttf', 20)
    font_small = ImageFont.truetype('arial.ttf', 14)
except Exception:
    font_big = ImageFont.load_default()
    font_med = ImageFont.load_default()
    font_small = ImageFont.load_default()

text = 'GENERATIVE AI'
text_width = draw.textbbox((0, 0), text, font=font_big)[2]
draw.text((450 - text_width // 2, 70), text, fill=(144, 238, 195), font=font_big)

text = 'Central Tool Room & Training Centre (Govt. of India)'
text_width = draw.textbbox((0, 0), text, font=font_med)[2]
draw.text((450 - text_width // 2, 150), text, fill=(230, 240, 244), font=font_med)

text = 'Certificate No: 4444776'
text_width = draw.textbbox((0, 0), text, font=font_small)[2]
draw.text((450 - text_width // 2, 230), text, fill=(228, 229, 229), font=font_small)

draw.text((180, 330), 'Issued in June 2026', fill=(160, 200, 220), font=font_small)
draw.text((180, 360), 'Laxmipriya Swain', fill=(255,255,255), font=font_med)

img.save(cert_dir / 'genai.jpg', quality=90)

# Create a valid PDF resume file.
pdf_objects = []
content = (
    "BT\n"
    "/F1 18 Tf\n"
    "50 780 Td\n"
    "(Laxmipriya Swain - Resume) Tj\n"
    "0 -26 Td\n"
    "/F1 11 Tf\n"
    "(Portfolio AI/ML Developer) Tj\n"
    "0 -24 Td\n"
    "(Email: laxmi@example.com) Tj\n"
    "0 -22 Td\n"
    "(Portfolio: https://example.com) Tj\n"
    "ET"
)
content_bytes = content.encode('latin-1')

objects = [
    b'<< /Type /Catalog /Pages 2 0 R >>',
    b'<< /Type /Pages /Kids [3 0 R] /Count 1 >>',
    b'<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] /Resources << /Font << /F1 4 0 R >> >> /Contents 5 0 R >>',
    b'<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>',
    f'<< /Length {len(content_bytes)} >>\nstream\n'.encode('latin-1') + content_bytes + b'\nendstream',
]

pdf = bytearray(b'%PDF-1.4\n')
offsets = [0]
for index, obj in enumerate(objects, start=1):
    offsets.append(len(pdf))
    pdf.extend(f'{index} 0 obj\n'.encode('latin-1'))
    pdf.extend(obj)
    pdf.extend(b'\nendobj\n')

xref_start = len(pdf)
pdf.extend(f'xref\n0 {len(objects) + 1}\n'.encode('latin-1'))
pdf.extend(b'0000000000 65535 f \n')
for offset in offsets[1:]:
    pdf.extend(f'{offset:010d} 00000 n \n'.encode('latin-1'))

pdf.extend(f'trailer\n<< /Root 1 0 R /Size {len(objects) + 1} >>\nstartxref\n{xref_start}\n%%EOF'.encode('latin-1'))

(static_dir / 'resume.pdf').write_bytes(pdf)
print('Generated resume.pdf and certificate image successfully.')
