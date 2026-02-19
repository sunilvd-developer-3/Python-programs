num = int(input("Enter a number: "))
flag = 0

if num > 1:
    for i in range(2, num):
        if num % i == 0:
            flag = 1
            break

if flag == 0 and num > 1:
    print("Prime Number")
else:
    print("Not a Prime Number")
