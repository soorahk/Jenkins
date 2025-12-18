from PIL import Image

PNG_Image = Image.open("naruto_first.png").convert("RGB")
PNG_Image.save("naruto.jpg", "jpeg")
