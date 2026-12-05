from pathlib import Path
def readfileandfolder():
    path = Path("")
    items = list(path.rglob("*"))
    for i, item in enumerate(items):
        print(f"{i + 1}  :  {item}")


def createfile():
    try:
        readfileandfolder()
        name = input("please tell your file name :- ")
        p = Path(name)
        if not p.exists():
            with p.open("w") as fs:
                data = input("what you want to write in this file :- ")
                fs.write(data)
            print("file created successfully")
        else:
            print("this file already exist")
    except Exception as err:
        print(f"an error occured as {err}")


def readfile():
    try:
        readfileandfolder()
        name = input("which file you want to read :- ")
        p = Path(name)
        if p.exists() and p.is_file():
            with p.open("r") as fs:
                print(fs.read())
            print("readed successfully")
        else:
            print("file doesnot exsit")
    except Exception as err:
        print(f"an error occured as {err}")


def updatefile():
    try:
        readfileandfolder()
        name = input("which file you want to update :- ")
        p = Path(name)
        if p.exists() and p.is_file():
            print("press 1 for changing the name of file:-")
            print("press 2 for overwriting the data of your file:-")
            print("press 3 for appending some content in your file")

            res = int(input("please tell your response :- "))
            if res == 1:
                name2 = input("please tell your new file name  :- ")
                p.rename(Path(name2))
                print("file name changed successfully")
            elif res == 2:
                with p.open("w") as fs:
                    data = input("please tell your new content this will be override :- ")
                    fs.write(data)
            elif res == 3:
                with p.open("a") as fs:
                    data = input("please tell what you want to append  :- ")
                    fs.write(data)
            else:
                print("invalid response")
        else:
            print("file doesnot exsit")
    except Exception as err:
        print(f"an error occured as {err}")


def deletefile():
    try:
        readfileandfolder()
        name = input("which file you want to delete :- ")
        p = Path(name)

        if p.exists() and p.is_file():
            p.unlink()
            print("file deleted successfully")
        else:
            print("file doesnot exsit")
    except Exception as err:
        print(f"an error occured as {err}")


print("press 1 for creating a file")
print("press 2 for reading a file")
print("press 3 for updating a file")
print("press 4 for deletion a file")

check = int(input("please tell your response :- "))
if check == 1:
    createfile()
elif check == 2:
    readfile()
elif check == 3:
    updatefile()
elif check == 4:
    deletefile()
else:
    print("invalid response")