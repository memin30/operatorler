import random
operatorler=["+","-","*","/","//","**"]
operator=random.sample(operatorler,3)
soru=str(random.randint(1,10)),operator[0],str(random.randint(1,10)),operator[1],str(random.randint(1,10))
print(type(soru))
print(soru)

ayirici=""
soru=ayirici.join(soru)
print(soru)

cevap=float(input("Cevabınızı giriniz: "))

sonuc=eval(soru)
print(eval)

if sonuc==cevap:
   print("Doğru cevap tebrikler")
else:
   print(f"Cevabınız yanlış,doğru cevap {sonuc} olacaktı")