def add_contact():

    n=input("\nEnter the Name : ")
    p=input("Enter the Number : ")
    d[n]=p


def search_contact():
    
    x=input("\nEnter the contact to search : ")
    a=list(d.items())
    y=0
    for i in a:
        if (x.lower()==i[0].lower()):
            print("Name : ",i[0])
            print("Phn Num : ",i[1])
            print()
            y+=1
        
    if y==0:
        print("Name not found")


def delete_contact():
    
    x=input("\nEnter the contact to delete : ")
    if x in d:
        del d[x]
        print("Contact deleted")
    else:
        print("Contact not found")


def display():
    print()
    if d:
        for i, j in d.items():
            print(i, ":", j)
    else:
        print("Contact book is empty!")


    
print("****Contact Book****\n")
print("1.ADD Contact\n2.SEARCH Contact\n3.DELETE Contact\n4.DISPLAY Contact\n5.EXIT")
d={}
while(1):
    n=int(input("\nEnter the choice : "))

    if n==1:
        add_contact()
    elif n==2:
        search_contact()
    elif n==3:
        delete_contact()
    elif n==4:
        display()
    elif n==5:
        break
    else:
        print("Enter the valid choice!!!")




