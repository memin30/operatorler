import random

def soru_olustur():
    # Rastgele iki sayı seç
    sayi1 = (random.randint(1, 20))
    sayi2 = (random.randint(1, 20))

    # Rastgele bir işlem seç
    islem = random.choice(['+', '-', '*', '/'])

    if islem == '+':
        soru = f"{sayi1} + {sayi2}"
        cevap = sayi1 + sayi2
    elif islem == '-':
        soru = f"{sayi1} - {sayi2}"
        cevap = sayi1 - sayi2
    elif islem == '*':
        soru = f"{sayi1} * {sayi2}"
        cevap = sayi1 * sayi2
    else:  # Bölme işlemi
        # Bölme işlemi için sıfır hatasını engellemek amacıyla
        if sayi2 == 0:
            sayi2 = random.randint(1, 20)
        soru = f"{sayi1} / {sayi2}"
        cevap = sayi1 / sayi2

    return soru, cevap


soru, dogru_cevap = soru_olustur()


print("Soru:", soru)


cevap = float(input("Cevabınızı giriniz: "))

# Kullanıcının cevabını kontrol et
try:
    if float(cevap) == dogru_cevap:
        print("Tebrikler, doğru cevap!")
    else:
        print(f"Üzgünüm, doğru cevap {dogru_cevap} idi.")
except ValueError:
    print("Lütfen geçerli bir sayı giriniz.")
