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

    for FolderName,SubFolafer,FileName in os.walk(DirectoryName):
        for Fname in FileName:
            Fname = os.path.join(FolderName,Fname)

            CheckSum = CalculateCheckSum(Fname)

            if CheckSum in Duplicate:
                Duplicate[CheckSum].append(Fname)
            else:
                Duplicate[CheckSum] = [Fname]

    return Duplicate            

def DeleteDuplicate(DirectoryName):

    MyDict = FindDuplicate(DirectoryName)

    Result = list (filter(lambda X : len(X) > 1,MyDict.values()))

    Count = 0
    TotalDeleted = 0
    for value in Result:
        Count = 0
        for subvalue in value:
            Count = Count + 1
            if (Count > 1):
                TotalDeleted = TotalDeleted + 1
                print("Duplicate fount :",subvalue)
                # os.remove(subvalue)

    print("Total deleted files :",TotalDeleted)



def main():
    DeleteDuplicate("Test")
    


if __name__ == "__main__":
    main()