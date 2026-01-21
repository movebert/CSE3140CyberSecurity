import subprocess

password_open = open("MostCommonPWs")
password_read = password_open.read()
password_list = password_read.splitlines()

username_open = open("gang")
username_read = username_open.read()
username_list = username_read.splitlines()

for username in username_list:
    for password in password_list:
        login_try = subprocess.run(["python3", "Login.pyc", username, password], capture_output=True)
        
        if b"successful" in login_try.stdout:
            print(username)
            print(password)

#print(password_list)
## login account name: SkyRedFalcon914



