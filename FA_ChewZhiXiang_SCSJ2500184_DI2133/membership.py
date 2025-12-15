'''print ("welcome to segi swimming pool system")

class  Register :
    userinput = input('name')
    userinput = input('age')
    userinput = input('membership')
    
    name = ('Enter what is ur name')
    age =('enter how old are u')
    membership =('Enter your membership type')

print("name","age","membership")

'''



class Book :
    def__init__(self, title, author) 
        self.title = title 
        self.author = author
    
    def disply_info():
        print(f"Tittle:{self.title},Author:{self.author}") 

from library_module import book

books = {
    "python 101":"Philip Robbins"
    "Data Science" "Jannah Mohd"
}

title = input("Enter book title :")
author = input ("Enter book author:")
book[title]=author

with open ("book.txt","w") as f:
    lines = file.readlines()

print ("\nBook List from file:")
for line in lines :
    t, a=line.strip().split(":")
    b = book(t,a)
    b.display_info()

'''
age =input ("Enter ur age")

if age <= 12 :
    print("Not eligible for membership")

elif age >= 12 <=60 :
    print("standard membership granted")

else:
    print("senior membership granted ")
    
'''









