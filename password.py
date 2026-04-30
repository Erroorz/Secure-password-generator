import random
password = []
chars = [
    'a','b','c','d','e','f','g','h','i','j','k','l','m',
    'n','o','p','q','r','s','t','u','v','w','x','y','z',
    'A','B','C','D','E','F','G','H','I','J','K','L','M',
    'N','O','P','Q','R','S','T','U','V','W','X','Y','Z',
    "!","?","#","%","/",1,2,3,4,5,6,7,8,9,0
]
print("Generate a strong password")
Service = input("For what service would you like to use this password: ")
while True:
    length = int(input("Enter password lenght:"))
    if length < 6:
        print("Enter a bigger number and try again!")
    else:
        break


for _ in range(length):
    password.append(str(random.choice(chars)))

result = "".join(password)
print("Thank you")
print(f"Your new password for {Service} is:",result)
choice = input(f"Would you like to save the password for {Service}: (y/n)").lower()

if choice == "y":
    with open(".password.txt", "a") as f:
        f.write(f"{Service}:{result}\n")
else:
    exit()
