# 6 : 1 * 2 * 3 * 4 * 5 * 6 
def Factorial(no):
    Fact = 1
    for i in range(1,no+1):
        Fact = Fact * i
    return Fact

def main():

    Value = int(input("Enter number "))
    Ret = Factorial(Value)

    print(f"Factorial of {Value} is {Ret}")

if __name__ == "__main__":
    main()