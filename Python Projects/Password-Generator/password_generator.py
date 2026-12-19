import random,string
#ask the user how many letters
Letters=int(input("How many letters to include ").strip())
Numbers=int(input("How many numbers to include ").strip())
Symbols=int(input("How many symbols to include ").strip())



letters=string.ascii_lowercase
numbers=string.digits
symbols=string.punctuation


password=[]

for i in range(0,Letters):
    password.append((random.choice(letters)))
for i in range(0,Numbers):
       password.append((random.choice(numbers)))
for i in range(0,Symbols):
            password.append((random.choice(symbols)))
random.shuffle(password)
password=''.join(password)
print(password)

    



# import random, string
# length=int(input("enter length of password "))

# def randomword(length):
#    letters = string.ascii_lowercase
#    return ''.join(random.choice(letters) for i in range(length))

# print(randomword(length))

