import qrcode
from qrcode.constants import ERROR_CORRECT_M

url = 'https://www.bilibili.com/video/BV1pB15zkET9/'
qr = qrcode.QRCode(version=None, error_correction=ERROR_CORRECT_M, box_size=12, border=2)
qr.add_data(url)
qr.make(fit=True)
img = qr.make_image(fill_color='#1d2126', back_color='#ffffff')
img.save('assets/qr-bilibili.png')
print(img.size)
