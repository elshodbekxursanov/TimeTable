import qrcode
from io import BytesIO

def generate_qr(url):
    qr = qrcode.make(url)
    buffer = BytesIO()
    qr.save(buffer)
    return buffer