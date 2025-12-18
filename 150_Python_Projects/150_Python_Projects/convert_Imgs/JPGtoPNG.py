from PIL import Image

JPG_Image = Image.open("naruto_first.jpg").convert("RGB")
JPG_Image.save("naruto_first_new.png", "png")
