n=int(input("Enter number:"))
sum=0
p=n
while p>0:
    digit=p%10
    sum=sum+digit**3
    p=p//10
if n==sum:
    print("Armstong number")
else:
    print("Not armstong number")