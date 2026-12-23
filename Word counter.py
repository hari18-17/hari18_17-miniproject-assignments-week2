f=open("context.txt","w")
f.write("HI HOW ARE YOU.\nNICE TO MEET YOU.\nTHANK YOU")
f.close()

file=open("context.txt","r")
x=file.read()

tot=len(x)
print("Total number of characters : ",tot)

w=x.split()
print("Total number of Words : ",len(w))

l=x.splitlines()
print("Total number of Lines : ",len(l))
file.close()
