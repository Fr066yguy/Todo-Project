#import datetime as dt
import json
import sys

__FILE__ = "data.json"
def delkey(key):
    with open("data.json", "r") as file:
        todos = json.load(file)
    del todos[key]
    with open("data.json", "w") as file:
        json.dump(todos, file, indent=4)
def jsondump(file,jsn):
    try:
        with open(file,"r") as fle:
            dta = json.load(fle)
    except FileNotFoundError:
        with open(file,"x") as fle:
            fle.close()
        with open(file,"a") as fle:
            fle.write("[]")
        with open(file,"r") as fle:
            dta = json.load(fle)
    with open(file,"w") as fle:
        json.dump(dta + jsn,fle,indent=4)
def jsnload(file):
    with open(file,"r") as fle:
        global dta
        dta = json.load(fle)
    return dta
def alltomd():
    with open("all.md","w") as file:
        for key in jsnload(__FILE__):
            file.write(key[0])
            file.write("\n")
            file.write(key[1])
def ne():
    print("Please Enter a Entre:")
    a = input("Title >>> ")
    b = input("Message >>> ")
    jsn = [
        [a,b]
    ]
    jsondump(__FILE__,jsn)
def readae():
    #for key in jsnload(__FILE__):
    #    print(key[0],":")
    #    print(key[1])
    for i, key in enumerate(jsnload(__FILE__)):
        print(f"[{i + 1}] {key[0]}")
    inp = input(">>>")
    GOTCKEY = False
    try:
        for i, key in enumerate(jsnload(__FILE__)):
            if int(inp) - 1 == i:
                GOTCKEY = True
                print(key[1])
            if not GOTCKEY:
                print("Incorrect key.")
    except ValueError:
        print("Incorrect Input")
def makebckup(file,newname):
    with open(newname,"x") as fle:
        fle.close()
    with open(newname,"w") as fle:
        fle.write("[]")
        fle.close()
    dta = jsnload(file)
    jsondump(newname,dta)
    print("Duplecated Json File Sucessfully")
def menu():
    print("Menu")
    print("1 -> New\n2 -> Read\n3 -> To MD\n4 -> Make Backup\n5 -> Exit\n6 -> Deleate")
    inp = input(">>>")
    if inp == "1":
        ne()
    elif inp == "2":
        readae()
    elif inp == "3":
        alltomd()
    elif inp == "4":
        name = input(">>>")
        makebckup(__FILE__,name + ".json.bak")
    elif inp == "5":
        sys.exit(0)
    elif inp == "6":
        for i, key in enumerate(jsnload(__FILE__)):
            print(f"[{i + 1}] {key[0]}")
        myinp = input(">>>")
        print("Deleate TODO?")
        inptw = input(" Y/N")
        if "y" in inptw.lower():
            delkey(int(myinp) - 1)
    else:
        print("Invalid!")
if __name__ == "__main__":
    while True:
        menu()
