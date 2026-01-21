from Crypto.PublicKey import RSA

secret_code = b"guessme"

key = RSA.generate(2048)

public_key = key.publickey().export_key()
with open("e.key", "wb") as f:
    f.write(public_key)

private_key = key.export_key(passphrase=secret_code)
with open("d.key", "wb") as f:
    f.write(private_key)

print("Created Key pairs!")