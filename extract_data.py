from PIL import Image
import numpy as np

def convert_decimal(byte):
    num = 0
    for elem in byte:
        num = num*2 + int(elem)
    return num

img = Image.open("hidden.png").convert("L")
img_matrix = np.array(img)
flat = img_matrix.flatten()
secret = ""
length = convert_decimal(flat[0:32] & 1)
if length % 8 != 0:
    raise ValueError("Invalid Message")
elif length + 32 > flat.size:
    raise ValueError("Invalid Image Size")

for i in range(32,length+32,8):
    byte = flat[i:i+8] & 1
    num = convert_decimal(byte)
    secret +=chr(num)
print("Secret Message :",repr(secret))

