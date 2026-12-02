# у которых цифра, находящаяся в разряде сотен равна 2.

n = 132345
s= str(n)[-3]
print(s)

# ------------------------------------------------------------------
# нечётных пятизначных элементов последовательности

file = list(map(int,open("17_22469.txt").readlines()))
print(file)

mas=[]
for i in range(len(file)):
    if abs(file[i]) %2 != 0 and len(str(abs(file[i]))) == 5:
        mas.append(file[i])
print(mas)

# -----------------------------------------------------------
# Найти сумму цифр числа
n = -12345

s = str(abs(n))
a = 0
for i in range(len(s)):
    a += int(s[i])
print(a)

# Найти сумму нечетных цифр числа
n = -12345

s = str(abs(n))
a = 0
for i in range(len(s)):
    if int(s[i])%2!=0:
        a += int(s[i])
print(a)

# делится на свою наибольшую цифру

n = -129345
mas = []
s = str(abs(n))
for i in range(len(s)):
    mas.append(int(s[i]))
if  abs(n)%max(mas)==0:
    print(True)
else:
    print(False)
