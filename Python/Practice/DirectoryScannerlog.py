import sys
import os

def DirectoryScanner(DirectoryPath):
    print("Files from the directory are ")
    fobj = open("MarvellousLog.txt","w")
    fobj.write("Marvellous Automation Script \n")
    fobj.write("Files from the directory are \n")

    for FolderName,SubFolder,FileName in os.walk(DirectoryPath):
        for FName in FileName:
            fobj.write(FName+"\n")
    fobj.close()
    
def main():
    Border = "-" *40
    print(Border)
    print("Marvellous Automation Script")
    print(Border)

    if(len(sys.argv) == 2):
        if(sys.argv[1] == "--h" or sys.argv[1] == "--H"):
            print("This automation is used to travel the Directory")
            print("For better Usage please check --u Flag")
        elif(sys.argv[1] == "--u" or sys.argv[1] == "--U"):
            print("Please excecute the Script as")
            print("Python FileName.py DirectoryName")
            print("Directory name should be absolute path")
        else:
            DirectoryScanner(sys.argv[1])
    else:
        print("Invalid number of arguments")
        print("please use --h or --u for more information")
    
    print(Border)
    print("Thank you for using Marvellous Automation Script")
    print(Border)

if __name__ == "__main__":
    main()