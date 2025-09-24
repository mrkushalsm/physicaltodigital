from rembg import remove
from PIL import Image

input_path = "/home/mrkus/Downloads/Anger-Management-Certificate-Of-Completion-790x790.jpg"
output_path = "/home/mrkus/Downloads/Anger-Management-Certificate-Of-Completion-790x790.jpg_no_bg.png"
input_image = Image.open(input_path)
input_image = remove(input_image)
new_size = (input_image.width * 4, input_image.height * 4)
up_img = input_image.resize(new_size, resample=Image.LANCZOS)
up_img.save(output_path)