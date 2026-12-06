import sys

def main():
    if(len(sys.argv) == 2):
        if(sys.argv[1] == "--h" or sys.argv[1] == "--H"):
            print("Help")
            print("This automation is used to travel the Directory")
            print("For better Usage please check --u Flag")
        elif(sys.argv[1] == "--u" or sys.argv[1] == "--U"):
            print("Usage")
            print("Please excecute the Script as")
            print("Python FileName.py DirectoryName")
            print("Directory name should be absolute path")
        else:
            DirectoryName = sys.argv[1]
            print("Directory name is ",DirectoryName)
    else:
        print("Invalid number of arguments")
        print("please use --h or --u for more information")

if __name__ == "__main__":
    main()