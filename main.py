import qrcode #library to use to generate qr code from the urls

img = qrcode.make("https://www.google.com") #giving the url which return the image

img.save("QRcode.png") #saving the image in png format



