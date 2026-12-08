##########################################################
#
#   Importing required libraries
#
##########################################################

import sys
import os
import time
import schedule

##########################################################
#
#   Function name :     DirectoryScanner
#   Input :             Name of Directory
#   Description :       Deletes all empty files periodically
#   Date :              19/07/2026   
#   Author :            Vansh Sameer Pandit
#
##########################################################

def DirectoryScanner(DirectoryPath):
    Border = "-" *40

    TimeStamp = time.ctime()
    LogFileName = "Marellous%s.log"%(TimeStamp)
    LogFileName = LogFileName.replace(" ","_")
    LogFileName = LogFileName.replace(":","_")

    ret = False

    ret = os.path.exists(DirectoryPath)

    if(ret == False):
        print("Marvellous Automation error : There is no such directory with name", DirectoryPath)
        return

    ret = os.path.isdir(DirectoryPath)

    if(ret == False):
        print("Marvellous Automation error : it is not a directory named ",DirectoryPath)
        return
    
    print("Log file gets created with name :",LogFileName)
    
    fobj = open(LogFileName,"w")
    fobj.write(Border+"\n")
    fobj.write("Marvellous Automation Script \n")
    fobj.write(Border+"\n\n")
    fobj.write("Files from the directory are \n\n")
    fobj.write(Border+"\n")

    TotalFiles = 0
    EmptyFiles = 0

    for FolderName,SubFolder,FileName in os.walk(DirectoryPath):
        for FName in FileName:
            TotalFiles = TotalFiles +1
            FName = os.path.join(FolderName,FName)
            fobj.write(f" {FName} : {os.path.getsize(FName)} bytes\n")

            if(os.path.getsize(FName) == 0):
                EmptyFiles = EmptyFiles +1
                os.remove(FName)

    fobj.write(Border+"\n")
    fobj.write(f"Total Files Scanned  {TotalFiles}  \n")
    fobj.write(f"Total empty files Found and delete: {EmptyFiles}  \n")   

    fobj.write(Border+"\n")
    fobj.write("Log file gets created at "+TimeStamp)
    fobj.write("\n"+Border+"\n")
    fobj.close()

##########################################################
#
#   Function name :     Main
#   Input :             Command Line arguments
#   Description :       It Controlls script
#   Date :              19/07/2026   
#   Author :            Vansh Sammer Pandit
#
##########################################################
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
            schedule.every(1).minute.do(DirectoryScanner,sys.argv[1])
            
            while(True):
                schedule.run_pending()
                time.sleep(1)
    else:
        print("Invalid number of arguments")
        print("please use --h or --u for more information")
    
    print(Border)
    print("Thank you for using Marvellous Automation Script")
    print(Border)

##########################################################
#
#   Started of the automation script
#
##########################################################
if __name__ == "__main__":
    main()