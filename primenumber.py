num=17
prime=True
for i in range (2,18):
    if(num%i == 0):
        prime=False
    else:
        prime=True

print("The number is prime",num)

