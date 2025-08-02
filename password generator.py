import random
import string
def generate_password(length):
    characters=string.ascii_letters+string.digits+string.punctuation
    if length<5:
        return("password length must be greater than 5 characters")
    password=''.join(random.choice(characters) for _ in range(length))
    return password
def main():
    try:
        length=int(input("enter the length of the password"))
        password=generate_password(length)
        print("generated password",password)
    except(ValueError):
        print("enter valid input")   
if __name__== "__main__":
    main()
