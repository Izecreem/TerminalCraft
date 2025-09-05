#This is a survival game based in the terminal
#To play, make sure you have tcmf.py in your "Home" directory
#Then, in terminal type "python3 tcmf.py"
#TerminalCraft v1.0.0 By: Logan Lombardi
#Modifications are allowed as long as credit is given to Logan Lombardi in ditrbution
#if something breaks, its prob craftings fault
#oh and, why the flip are you here? just run the file and leave the code alone (unless you are the CS teacher, then go right ahead)

import os   
import sys
import random

print("TerminalCraft v1.0.0")

wood = 1
inv = []
HasWorkbench = False
stone = 0
iron = 0
hp = 100
day = 0 
HasKey = False 

print("you are on a island")
print("your actions are, get wood, craftwb, inv, commands, craftcommands, save, load, and sleep")

while True:

    if hp == 0:
        print("you died!")
        os.remove("SaveFile.txt")
        print("save file removed, you suck at this")
        sys.exit()

    if day == 1:
        print("Hunters will attack every night. Your axe will only last 2 more nights")
     
    if day == 2:
        print("one day left on your axe")
    
    if day == 3:
        print("your axe has broken")
        inv.remove("Stone Axe")
    
    if day == 4:
        print("today you found a strange temple, inside requires a key")
        print("your goal is to find a way to craft this key and beat the temple")

    

    usr = input("action: ")


#=================commands and main game function================(everything below here)
    if usr == "get wood":
        randwood = random.randint(1, 4)
        wood += randwood
        print("you have ", wood, " wood")
        if "Wooden Axe" in inv:
             wood += 5
        
        elif "Stone Axe" in inv:
            wood += 10

#==============craft workbench=================================
    elif usr == "craftwb" and HasWorkbench is False:
        if wood < 5:
            print("not enough wood")
        else:
            print("you crafted a workbench")
            print("use command 'craft' from now on")
            HasWorkbench = True
            wood -= 5
#======================exit==================================== (DONT EDIT THIS AT ALL)
    elif usr == "exit":
            sys.exit()

#=======================inventory============================== 
    elif usr == "inv":
        print("Inventory: ", inv, " Workbench: ", HasWorkbench, " Wood: ", wood, "Stone: ", stone, "Iron: ", iron, "HP:", hp)
    
#=======================crafting=============================== (this one is big and modified all the time)
    elif usr == "craft" and HasWorkbench is True:
        print("you have ", wood, "wood")
        cmui = input("craft: ")
        
        if cmui == "stick" and wood > 2:
            wood -= 2
            inv.append("stick")
            print("crafted stick")
        
        elif cmui == "wdaxe" and "stick" in inv and wood > 3:
            print("made axe")
            inv.remove("stick")
            wood -= 3
            inv.append("Wooden Axe")

        elif cmui == "wdpickaxe" and "stick" in inv and wood > 3:
            print("Made Pickaxe")
            print("you can now use the 'mine' command")
            inv.remove("stick")
            wood -= 3
            inv.append("Wooden Pickaxe")
        
        elif cmui == "stnaxe" and "stick" in inv and stone > 3:
            print("crafted stone axe")
            inv.remove("stick")
            stone -= 3
            inv.append("Stone Axe")
            if "Wooden Axe" in inv:
                inv.remove("Wooden Axe")
        
        elif cmui == "sword" and "stick" in inv and iron > 2:
            print("made sword")
            inv.remove("stick")
            iron -= 3
            inv.append("Sword")

#===================mining============================        
    elif usr == "mine" and "Wooden Pickaxe" in inv:
        randore = random.randint(1, 10)
        if randore < 5:
            stone += 3
            print("you have ", stone, "stone")
        elif randore > 5:
            iron += 1
            print("you have ", iron, "iron")

#=================command lists=======================
    elif usr == "commands":
        print("craft, get wood, mine, inv, sleep, save, load")
    
    elif usr == "craftcommands":
        print("stick, wdaxe, wdpickaxe, stnaxe")

#========================sleep=========================
    elif usr == "sleep":
        print("you sleep and a hunter attacks you at night")
        if "Stone Axe" in inv or "Sword" in inv:
            print("you survied the night")
            day += 1
            print("it is now day", day)

        elif "Wooden Axe" in inv:
            print("You survived, but lost half health.")
            hp -= 50
            day += 1
            print("it is now day", day)

        else:
            print("you are dead!")
            print("you had no weapons!")
            os.remove("SaveFile.txt")
            print("save file removed, damn, first time?")
            sys.exit()

#=================save/load===============================(DONT EDIT THIS AT ALL)
    elif usr == "save":
        with open("SaveFile.txt", "w") as f:
         f.write(str(wood) + "\n")
         f.write(("1" if HasWorkbench else "0") + "\n")   
         f.write(str(stone) + "\n")
         f.write(",".join(inv) + "\n")
         f.write(str(iron) + "\n")
         f.write(str(hp) + "\n")
         f.write(str(day) + "\n")
         f.write("why are you digging through game files? cheater." + "\n")
        

    elif usr == "load":
        with open("SaveFile.txt", "r") as f:
            sfd = f.readlines()
        wood = int(sfd[0].strip())
        HasWorkbench = bool(int(sfd[1]))
        stone = int(sfd[2].strip())
        inv = sfd[3].strip().split(",")
        iron = int(sfd[4].strip())
        hp = int(sfd[5].strip())
        day = int(sfd[6].strip())

#===================easter eggs===========================(share these all you want)

    elif usr == "sigma":
        print("you not are sigma")
    
    elif usr == "ohio":
        print("bro still carrying that meme in the big 25?")

    elif usr == "67":
        print("hardey har har")
    
    elif usr == "skibidi":
        print("really?, thats it")
        print("get your save file deleted")
        os.remove("SaveFile.txt")
        sys.exit()



