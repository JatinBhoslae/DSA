n1=int(input("Enter a first number  : "))
n2=int(input("Enter a second number : "))
CFn1=[]
CFn2=[]
for i in range(1,n1+1):
    if n1%i == 0:
        CFn1.append(i)
for i in range(1,n2+1):
    if n2%i == 0:
        CFn2.append(i)
CF = []
small = min(n1,n2)
for i in range(1,small+1):
    if n1%i == 0 and n2%i == 0:
        CF.append(i)
print(CFn1)
print(CFn2)
print(CF)

'''max = CF[0]
for i in range(1,len(CF)):
    if CF[i]>max:
        max = CF[i]
print(max)'''
a = len(CF)
print(CF[a-1])
