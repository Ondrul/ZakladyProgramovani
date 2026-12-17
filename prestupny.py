i = int(input())

if i % 4 == 0 and (i % 100 != 0 or i % 400 == 0): 
    print("je prestupny")
else: 
    print("neni prestupny")
c = 0
for i in range(1889,2031):
    if i % 4 == 0 and (i % 100 != 0 or i % 400 == 0): 
        c =c+1
        print(i)
print(c)
        


