a = input("Enter number:").split()
b = int(a[0])
for c in a:
    c = int(c)
    if c > b:
       b = c
print(b)
   
    