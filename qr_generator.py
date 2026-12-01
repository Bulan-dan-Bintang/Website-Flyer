import qrcode
import qrcode.image.svg

url = "https://Bulan-dan-Bintang.github.io/Website-Flyer/flyer/"

factory = qrcode.image.svg.SvgImage
img = qrcode.make(url, image_factory=factory)

with open("flyer_qr.svg", "wb") as f:
    img.save(f)