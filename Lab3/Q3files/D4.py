from Crypto.Cipher import AES
from Crypto.Util.Padding import pad
from Crypto.Util.Padding import unpad
from Crypto.Random import get_random_bytes 

variable = b'\x99\xf0!\xb3b^3?\xc9aF\x86\xde\xbe\r\r'
#print("Variable is: " + str(variable))

with open("Encrypted4", 'rb') as file:
    # Read the IV (typically AES.block_size bytes)
    iv = file.read(AES.block_size)
    # Read the remaining encrypted data
    encrypted_data = file.read()

# Create the AES cipher object with the retrieved IV
cipher = AES.new(variable, AES.MODE_CBC, iv)

decrypted_data = unpad(cipher.decrypt(encrypted_data), AES.block_size)
#     encrypted_files = file.read()

# cypher_decrypt = AES.new(variable, AES.MODE_CBC)

# decrypted_padded_data = cypher_decrypt.decrypt(encrypted_files)

# decrypted_data = unpad(decrypted_padded_data, AES.block_size)

print(f"Decrypted Data: {decrypted_data.decode('utf-8')}")