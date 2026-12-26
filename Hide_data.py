from PIL import Image
import matplotlib.pyplot as plt
import numpy as np

def convert_binary(num , stored_bit = 32):
    binary = ""
    if num == 0:
        return "0" * stored_bit
    while num != 0:
        binary = str(num%2) + binary
        num = num // 2
    while len(binary) < stored_bit:
        binary = '0' + binary
    return binary
    
path = input("Enter Image Path : ")
img = Image.open(path).convert("L")
secret = input("Enter Message : ");
binary = ""
img_matrix = np.array(img)
flat = img_matrix.flatten()

for char in secret:
    binary = binary + convert_binary(ord(char) , 8)

length = len(binary)

message = convert_binary(length) + binary

if len(message) > flat.size:
    raise ValueError("Image Size is Small")

for i in range(len(message)):
    flat[i] = (flat[i] & 254) | int(message[i])

hidden_image = Image.fromarray(flat.reshape(img_matrix.shape))
hidden_image.save("hidden.png")
plt.subplot(1,2,1)
plt.title("Original Image")
plt.axis("off")
plt.imshow(img,cmap = "gray")

plt.subplot(1,2,2)
plt.title("Data Hidden Image Image")
plt.axis("off")
plt.imshow(hidden_image,cmap = "gray")
plt.show()
