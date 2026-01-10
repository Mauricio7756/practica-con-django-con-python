import qrcode

texto = input("Ingrese el texto para generar el codigo QR:")
img = qrcode.make(texto)

textoomagen = input(" Ingrese un texto para IMG:")

img.save(textoomagen +".png")


