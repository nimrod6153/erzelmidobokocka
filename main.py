from browser import document
from browser.timer import set_timeout
import random

print("Created by Nimrod Mezofi")



def eredmeny():
    eredmeny = ""
    szam = random.randint(1,6)
    if szam == 1:
        document["cubeImg"].attrs["src"] = "öröm.png"
        eredmeny = "öröm"
        document["kiiras"].text = eredmeny
    elif szam == 2:
        document["cubeImg"].attrs["src"] = "düh.png"
        eredmeny = "düh"
        document["kiiras"].text = eredmeny
    elif szam == 3:
        document["cubeImg"].attrs["src"] = "szomorúság.png"
        eredmeny = "szomorúság"
        document["kiiras"].text = eredmeny
    elif szam == 4:
        document["cubeImg"].attrs["src"] = "undor.png"
        eredmeny = "undor"
        document["kiiras"].text = eredmeny
    elif szam == 5:
        document["cubeImg"].attrs["src"] = "meglepődés.png"
        eredmeny = "meglepődés"
        document["kiiras"].text = eredmeny
    elif szam == 6:
        document["cubeImg"].attrs["src"] = "félelem.png"
        eredmeny = "félelem"
        document["kiiras"].text = eredmeny


#öröm, düh, szomorúság, undor, meglepődés, félelem
def kattintas(ev):
    # animáció indul → töröljük a szöveget
    # 1.5 mp múlva írjuk ki az eredményt
    document["cubeImg"].attrs["src"] = ""
    document["kiiras"].text = ""
    set_timeout(eredmeny, 1500)

    
# a Python gomb-eseményt hozzákötjük a gombhoz
document["rollBtn"].bind("click", kattintas)

