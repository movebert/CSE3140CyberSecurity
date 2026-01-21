from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP
import sys

if len(sys.argv) != 2:
    print("Usage: python AD6.py EncryptedSharedKey")
    sys.exit(1)

encrypted_key_file = sys.argv[1]
secret_code = b"guessme"  

try:
    # Load private key
    with open("d.key", "rb") as f:
        private_key = RSA.import_key(f.read(), passphrase=secret_code)
    
    # Read encrypted session key
    with open(encrypted_key_file, "rb") as f:
        encrypted_session_key = f.read()
    
    # Decrypt the session key
    cipher_rsa = PKCS1_OAEP.new(private_key)
    decrypted_session_key = cipher_rsa.decrypt(encrypted_session_key)
    
    # Save decrypted key
    with open("DecryptedSharedKey", "wb") as f:
        f.write(decrypted_session_key)
    
    print("Successfully decrypted shared key to DecryptedSharedKey")
    
except Exception as e:
    print(f"You have been unable to decrypt the file! Error: {e}")
    sys.exit(1)