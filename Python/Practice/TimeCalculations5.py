# 6 : 1 * 2 * 3 * 4 * 5 * 6 
import time

def Factorial(no):
    Fact = 1
    for i in range(1,no+1):
        Fact = Fact * i
    return Fact

def main():

    Value = int(input("Enter number "))
    Starting = time.perf_counter()
    Ret = Factorial(Value)
    end = time.perf_counter()

    print("Factorial is :",Ret)
    print(f"Time is :{end - Starting:.5f}")

if __name__ == "__main__":
    main()