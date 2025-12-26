with open ('Ikram.txt' , 'w') as file:
    file.write("this is a random note btw..")
file.close()
with open ('Ikram.txt' , 'r') as file:
    data = file.readlines()
    print(" Sup....the name Jimbob mcgee the third")
    for line in data:
        word = line.split()
        print(word)
file.close()