f1=open("test1.txt","r")
f2=open("test.txt","w")
l=f1.readlines()

for i in range(len(l)):
    if i%2==0:
        f2.write(l[i])

f1.close()
f2.close()
print("copied successfully.")

