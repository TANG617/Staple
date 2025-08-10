from escpos.printer import Network

""" Seiko Epson Corp. Receipt Printer (EPSON TM-T88III) """
p = Network("10.0.8.192")

p.text("Hello World\n")
# p.image("logo.gif")
p.barcode('4006381333931', 'EAN13', 64, 2, '', '')
p.cut()