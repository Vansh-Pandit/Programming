import sys
import os
import hashlib

def CalculateCheckSum(FileName):
    fobj = open(FileName,"rb")
    hobj = hashlib.md5()

    Buffer = fobj.read(1024)

    while(len(Buffer)>0):
        hobj.update(Buffer)
        Buffer = fobj.read(1024)
    fobj.close()

    return hobj.hexdigest()

def FindDuplicate(DirectoryName):
    Ret = False
    Ret = os.path.exists(DirectoryName)
    if(Ret == False):
        print("Path Invalid")
        return
    Ret = os.path.isdir(DirectoryName)

    if(Ret == False):
        print("Directory Invalid")
        return

    Duplicate = {}

    Unique = 0
    Same = 0

    for FolderName,SubFolafer,FileName in os.walk(DirectoryName):
        for Fname in FileName:
            Fname = os.path.join(FolderName,Fname)

            CheckSum = CalculateCheckSum(Fname)

            print(f"{Fname} : {CheckSum}")
            if CheckSum in Duplicate:
                Same = Same + 1
                Duplicate[CheckSum].append(Fname)
            else:
                Duplicate[CheckSum] = [Fname]
                Unique = Unique +1

    print("Unique files found :",Unique)
    print("Duplicate files found :",Same)
            

            

            

def main():
    FindDuplicate("Test")
    


if __name__ == "__main__":
    main()