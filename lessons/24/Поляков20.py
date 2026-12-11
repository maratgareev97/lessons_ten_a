# В текстовом файле k7-100.txt находится цепочка из символов латинского алфавита A, B, C. Найдите длину самой длинной
# подцепочки, состоящей из символов C.

s='ABDCCCGFCCCCCCGFCGFCCSCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCC'
count = 0
m = 0
for i in range(len(s)):
    if s[i] == "C":
        count += 1
        if count > m:
            m = count
    else:
        count = 0
print(m)

s='ABDCCCGFCCCCCCGFCGFCCSCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCC'

mas = s.split("*")
print(mas)
