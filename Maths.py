def bmm(num1, num2):
    minim = min(num1, num2)
    for i in range(minim, 0, -1):
        if num1 % i == 0 and num2 % i == 0:
            return i


def kmm(num1, num2):
    maxim = maximum(num1, num2)
    for i in range(maxim, num1 * num2):
        if i % num1 == 0 and i % num2 == 0:
            return i

def minimum(num1, num2):
    if num1 > num2:
        return num1
    else:
        if num1 == num2:
            return num1
        else:
            return num2

def maximum(num1, num2):
    if num1 < num2:
        return num1
    else:
        if num1 == num2:
            return num1
        else:
            return num2
        

# def isprime(number): #آیا این عدد، عدد اول است
#     pass

# def allprimeupto(number): #لیست تمام اعداد اول کوچک تر از این عدد
#     pass

# number = int(input("Enter Your Number: "))
makhrag1 = int(input("makhrag aval ro vared konid: "))
makhrag2 = int(input("makhrag dovom ro vared konid: "))

print(f"Your bmm is {bmm(makhrag1, makhrag2)}")
print(f"Your kmm is {kmm(makhrag1, makhrag2)}")