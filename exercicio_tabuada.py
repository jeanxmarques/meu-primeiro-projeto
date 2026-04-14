n = int (input("Insira um numero que deseja saber a tabúada: "))
tab = 0

for cont in range(1,11):
    tab = n * cont
    print (f"{n} X {cont:2} = {tab}")
