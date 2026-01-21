from Crypto.PublicKey import RSA
from Crypto.Signature import pkcs1_15
from Crypto.Hash import SHA256
import os


dir = os.getcwd()


with open("Q3pk.pem", 'r') as f:
    public_signature_file = RSA.import_key(f.read())

sign_list = []
exe_list = []
exe_dict = {}

for files in os.listdir(dir):
    if ".exe.sign" in files:
        sign_list.append(files)
    elif "Q3.py" in files:
        pass
    elif "Q3pk.pem" in files:
        pass
    else:
        exe_list.append(files)

for items in (exe_list):
    if (items + ".sign") in sign_list:
        exe_dict[items] = items + ".sign"

for exe , sign in exe_dict.items():
    try:
        with open(exe, 'rb') as original_file:
            o_file = original_file.read()
        original_file_hash = SHA256.new(o_file)
        with open(sign, 'rb') as signed_file:
            s_file = signed_file.read()
        pkcs1_15.new(public_signature_file).verify(original_file_hash, s_file)
        print(exe)
    except(ValueError, TypeError):
        pass
