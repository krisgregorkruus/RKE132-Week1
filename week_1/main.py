greeting = "Hello, world"
print (greeting)
#kirjutada programm, mis küsib kasutajalt nime ja tervitab teda nimepidi
#Algus
#Küsi kasutajalt eesnimi
#Salvesta väärtus muutujasse first_name
#Väljastab tervitust: "Hello, <eesnimi>"!
#Lõpp


first_name = input("Enter your first name")
print ("Hello, " + first_name + "!")

#f-string
#print(f"Hello, (first_name)!")

#tehke nii, et programm küsiks kasutajalt mitte ainult eesnime, vaid ka perekonnanime ning tervitaks teda eesnime ja perekonnanimega
#Algus
#Küsi kasutajalt eesnimi
#Salvesta väärtus muutujasse first_name
#Küsi kasutajalt perekonnanimi
#Salvesta väärtus muutujasse __name__
first_name = input("Enter your first name")
__name__ = input("Enter your last name")
print ("Hello, " + first_name +  __name__ + "!")
