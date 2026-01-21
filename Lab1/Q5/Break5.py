import subprocess
import hashlib

username_open = open("gang")
username_read = username_open.read()
username_list = username_read.splitlines()

#if "SkyRedFalcon914" in username_list:
    #username_list.remove("SkyRedFalcon914")

#if "ForestPurpleFalcon522" in username_list:
    #username_list.remove("ForestPurpleFalcon522")

#if "RiverPurpleEagle658" in username_list:
    #username_list.remove("RiverPurpleEagle658")

#if "StarRedWolf267" in username_list:
    #username_list.remove("StarRedWolf267")

username_set = set(username_list)

#print(username_set)

hash_dict = {}

with open('HashedPWs', 'r') as file:
    for lines in file:
        if ',' in lines:
            key, value = lines.split(',', 1)
            hash_dict[key.strip()] = value.strip()

# for username in username_list:
#     if username in hash_dict:
#         print(username + hash_dict[username])

reverse_hash_dict = {value : key for key, value in hash_dict.items()}

password_open = open("PwnedPWs100k")
password_read = password_open.read()
password_list = password_read.splitlines()

exit_loops = False

guessed_pass_test = {}

for password in password_list:
    for i in range(0,10):
        for j in range(0,10):
            h = hashlib.sha256()
            password_used = password + str(i) + str(j)
            hashed_password = password + str(i) + str(j) #doing this so that when it gets hashed, it modifies this part of memory instead.
            h.update(bytes(hashed_password, 'utf-8'))
            hashed_guess = h.hexdigest()
            #print(hashed_guess)
            if hashed_guess in reverse_hash_dict:
                if reverse_hash_dict[hashed_guess] in username_set:
                    guessed_pass_test[reverse_hash_dict[hashed_guess]] = password_used


for username_value in guessed_pass_test:
    login_try = subprocess.run(["python3", "Login.pyc", username_value, guessed_pass_test[username_value]], capture_output=True)
    if b"successful" in login_try.stdout:
        print("USERNAME:")
        print(username_value)
        print("PASSWORD:")
        print(guessed_pass_test[username_value])

print("done!")
