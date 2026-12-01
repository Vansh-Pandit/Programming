# Accept : Multiple Parameter
# Return : Multiple Value

def Marvellous(Value1,Value2):
    print("Inside Marvellous : ",Value1,Value2)
    return 21,51            # Multiple

def main():
    ret1,ret2 = Marvellous(10,20);
    print("Returned value is : ",ret1,ret2)

if __name__ == "__main__":
    main()

