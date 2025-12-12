import  qrcode as Qr

Getting_Url = input("Enter The Url?").strip()
File_location= "QRCode.png"
qr= Qr.QRCode()
qr.add_data(Getting_Url)


Im= qr.make_image()

Im.save(File_location)

