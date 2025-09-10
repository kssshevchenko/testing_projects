import secrets
import string
pass_len = int(input("Pleace, tell me the length of password: "))
symbols = f"{string.ascii_letters}{string.punctuation}{string.digits}"
password = "".join(secrets.choice(symbols) for i in range(pass_len))
print(password)

with open("password.txt", "a") as file1:
    file1.write(f"{password}\n")
