import qrcode as qr
import os
print('Inserte el contenido de QR')
texto = input()

png = qr.make(texto)

png.save("Qr1.png")
