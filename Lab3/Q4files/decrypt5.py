from Crypto.Cipher import AES
from Crypto.Util.Padding import pad
from Crypto.Util.Padding import unpad
from Crypto.Random import get_random_bytes
from Crypto.Hash import MD5

BLOCKSIZE = 256
h = MD5.new()
count = 0
with open( 'R5.py' , 'rb') as afile:
    buf = afile.read(BLOCKSIZE)
    while len(buf) > 0:
        count = count + 1
        h.update(buf)
        buf = afile.read(BLOCKSIZE)
hf = h.digest()
bird = hf
detroit = AES.new(bird, AES.MODE_CBC)  #  cipher
##ogD = detroit.encrypt(pad((chicago), AES.block_size))
##fon = open(oUt, "wb")
##fon.write(detroit.iv)

with open("Encrypted5", 'rb') as file:
    # Read the IV (typically AES.block_size bytes)
    iv = file.read(AES.block_size)
    # Read the remaining encrypted data
    encrypted_data = file.read()

cipher = AES.new(hf, AES.MODE_CBC, iv)

decrypt_data = cipher.decrypt(encrypted_data)

print(f"Decrypted Data: {decrypt_data.decode('utf-8')}")