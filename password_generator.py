import secrets
import string

symbols = string.ascii_letters + string.punctuation + string.digits

def print_params():
    try:
        platform = input("Please, print the name of platform: ")
        pass_len = int(input("Please, print the length of password: "))
        return generating_password(platform, pass_len)
    except ValueError:
        return "Print a number"

def generating_password(platform, pass_len):
    try:
        if pass_len <= 0:
            return "Length of password can`t be a negative number"
        else:
            password = "".join(secrets.choice(symbols) for _ in range(pass_len))
    except TypeError:
        return "Print a number"

    with open("password.txt", "a") as file1:
        file1.write(f"platform: {platform}\npassword: {password}\n")
    return f"platform: {platform}, password: {password}"


if __name__ == "__main__":
    print(print_params())
    print(generating_password("test2", "fg"))
    print(generating_password("test1", 5))