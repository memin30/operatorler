import random
sayi=random.randint(1,100)
print(sayi)
tahmin=int(input("sayıyı tahmin edin: "))

while True or False:

    if tahmin>sayi:
        print("tahmininiz büyük")

    elif tahmin<sayi:
        print("tahmininiz küçük")

    else:
        print("tahmininiz doğru")
