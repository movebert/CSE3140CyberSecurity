from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad
import sys
import os

if len(sys.argv) != 2:
    print("Usage: python D6.py DecryptedSharedKey")
    sys.exit(1)

decrypted_key_file = sys.argv[1]

print("starting decryption! please wait...")

try:
    # Load the decrypted AES key
    with open(decrypted_key_file, "rb") as f:
        aes_key = f.read()
    
    # Use the same 16-byte IV from R6.py
    iv = b'ABCDEF1234567890'
    
    # Find all .encrypted files
    encrypted_files = [f for f in os.listdir('.') if f.endswith('.encrypted')]
    
    print(f"Found {len(encrypted_files)} files to decrypt")
    
    for encrypted_file in encrypted_files:
        # Determine original filename
        original_file = encrypted_file.replace('.encrypted', '')

        # Read encrypted content
        with open(encrypted_file, 'rb') as f:
            ciphertext = f.read()
        
        # Decrypt
        cipher = AES.new(aes_key, AES.MODE_CBC, iv)
        decrypted_padded = cipher.decrypt(ciphertext)
        decrypted_data = unpad(decrypted_padded, AES.block_size)
        
        # Write decrypted file
        with open(original_file, 'wb') as f:
            f.write(decrypted_data)
        
        # Remove the encrypted file and ransom note
        os.remove(encrypted_file)
        note_file = original_file + '.note'
        if os.path.exists(note_file):
            os.remove(note_file)
            print(f"Decrypted: {encrypted_file} -> {original_file}")
        
    print("All files successfully decrypted!")
        
except Exception as e:
    print(f"Error during decryption: {e}")
    sys.exit(1)