a = int(input("Введите число: "))
b = int(input("Введите число: "))
while a != 0 and b != 0:
    if a > b:
        print(a % b)
        a = a % b
    else:
        print(b % a)
        b = b % a
print(a+b)
