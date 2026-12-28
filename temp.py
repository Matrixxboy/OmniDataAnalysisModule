
import qrcode

# Enter your link here
url = "https://forms.gle/26wUrBW9kh4FZqE8A"

# Generate the QR code
qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=10,
    border=4,
)

qr.add_data(url)
qr.make(fit=True)

# Create and save the QR code image
img = qr.make_image(fill_color="black", back_color="white")
img.save("qr_code.png")

print("QR code generated successfully: qr_code.png")
