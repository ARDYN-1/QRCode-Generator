import qrcode
url = input("Enter your url: ").strip()
file_path = "D:\\New folder\\qrcode.png"

qr = qrcode.QRCode()

qr.add_data(url)

img = qr.make_image()
img.save(file_path)

print("Your QRcode is generated :)")