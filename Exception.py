age = int(input("Enter Your Age: "))

def test(num):
    if num < 0:
        raise Exception("Your Age Can't be Lower Than 0")
    
    if num > 150:
        raise Exception("Your Age Can't be Higher Than 150")


try:
    test(age)

except Exception as ex:
    print(ex)

else:
    print("Your Age is Correct")

finally:
    print("Thank You")