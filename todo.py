import json

__FILE__ = "data.json"

def jsondump(file,jsn):
    with open(file,"r") as fle:
        dta = json.load(fle)
    with open(file,"w") as fle:
        json.dump(dta + jsn,fle,indent=4)
def makebckup(file,newname):
    with open(newname,"x") as fle:
        fle.close()
    with open(newname,"w") as fle:
        fle.write("{}")
    dta = jsnload(file)
    jsondump(newname,dta)
    print("Duplecated Json File Sucessfully")
def jsnload(file):
    with open(file,"r") as fle:
        global dta
        dta = json.load(fle)
    return dta
def alltomd():
    with open("all.md","w") as file:
        for key in jsnload("data.json"):
            file.write(key[0])
            file.write("\n")
            file.write(key[1])
def ne():
    print("Please Enter a Entre:")
    a = input("Title >>> ")
    b = input("Message >>> ")
    c = True
    jsn = [
        [a,b,c]
    ]
    jsondump("data.json",jsn)
def readae():
    #for key in jsnload("data.json"):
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


def menu():
    print("Menu")
    print("1 -> New\n2 -> Read\n3 -> To MD\n4 -> Make Backup")
    inp = input(">>>")
    if inp == "1":
        ne()
    elif inp == "2":
        readae()
    elif inp == "3":
        alltomd()
    elif inp == "4":
        name = input(">>>")
        makebckup(__FILE__,name)
    else:
        print("Invalid!")
if __name__ == "__main__":
    while True:
        menu()
