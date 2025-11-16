l=[];
n=int(input("enter the range"));
for i in range(0,n):
    a=int(input("enter the number"));
    l.append(a);
print("the list is",l);
l2=[]
for i in l:
    if i%2==0:
        l2.append(i);
print("the even numbers are",l2);