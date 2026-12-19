# student_scores=[100,200,300,44]
# max=0
# for i in student_scores:
#     if i>max:
#         max=i

# print(f"This is the highest student score {max}")
# sum=0
# for i in range(0,101):
#     sum +=i
# print(sum)

for i in range(0,100):
    if i%3==0 and i%5==0:
        print("Fizzbuzz",end=",")
    elif i%3==0:
        print("Fizz")
    elif i%5==0:
        print("Buzz")
    else:
       print(i)