import qrcode
data = "https://pbs.twimg.com/media/Fg5iSm7WIAAN9xb?format=jpg&name=large"
qr = qrcode.make(data)
qr.save("codigo_qr.png")
print("QR generado: codigo_qr.png")