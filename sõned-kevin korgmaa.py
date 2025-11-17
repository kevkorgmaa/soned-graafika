"""
#Ül 1.

a=1 # Muutuja a väärtuseks antakse 1
b="a\n" # Muutuja b väärtuseks antakse sõnena a\n (\n on uue rea jaoks)
while a < 3: # Kui a on väiksem kui 3 siis läheb loopi sisse.
    print(b) # Prindib b väärtuse
    a +=1 # Lisab a-le 1
    
#Ül 2.

b="'Tere!'" # Muutuja b väärtuseks antakse Tere!
c='"Head aega!"' # Muutuja c väärtuseks antakse Head aega!
print(b) # Väljastab muutuja b väärtuse, milleks on 'Tere!*'
print("\n") # Lisab uue (tühja) rea
print(c) # Väljastab muutuja c väärtuse, ehk "Head aega!"

#Ül 3.

a="Tere" # Muutuja a väärtus on Tere
b="Tore" # Muutuja b väärtus on Tore
lause=a*3+"\\"+b # Muutuja lause on võrdne 3*a ehk 3 korda tere, \\, ja b väärtus.
print (lause) # Väljastab lause

#Ül 4.

nimi="loomariik" # Muutuja väärtuseks loomariik
print(nimi[0]+nimi[-1]) # Väljastab muutuja nimi kõige esimese koha indeksis ehk "L" ja lisab taha veel -1. koha indeksist ehk K

#Ül 5.

nimi1="Paide" # Muutuja nimi1 väärtus Paide
nimi2="Türi" # Muutuja nimi2 väärtus Türi
print("Tere,"[0],nimi1[-5],nimi2,"!") # väljastab Paide esimese tähe ehk P ja Türi

#Ül 6.


a = "A"  # Muutuja a väärtus "A"
b = 1  # Muutuja b väärtus 1
while b < 3:  # Tsükkel töötab kuni b < 3
    print(a, end=" ")  # Väljastab "A" samale reale
    b +=1 # Lisab muutuja b-le ühe

#Ül 7.

a = 10  # Muutuja a väärtus 10
b = 2  # Muutuja b väärtus 2
print(a > b)  # Kontrollib, kas a on suurem kui b (True)

#Ül 8.


a = 10
b = 2
print(a != b and b > 10)  # Kontrollib: a ei võrdu b JA b > 10 (False)
print(b == a or a >= 0)  # Kontrollib: b võrdub a VÕI a >= 0 (True)


#Ül 9.


from tkinter import *  # Impordib tkinteri
raam = Tk()  # Loob akna
raam.title("Tühi tahvel")  # Määrab akna pealkirja
tahvel = Canvas(raam, width=600)  # Loob joonistustahvli laiusega 600

tahvel.create_rectangle(50, 70, 100, 100, width=2, outline="blue")  # Joonistab sinise ristküliku
tahvel.create_text(50, 50, text="Tere!")  # Lisab teksti "Tere!"
tahvel.create_polygon(100, 100, 150, 150, 200, 100, fill="red", outline="black")  # Joonistab punase hulknurga

tahvel.pack()  # Kuvab tahvli aknas
raam.mainloop()  # Käivitab akna
"""
