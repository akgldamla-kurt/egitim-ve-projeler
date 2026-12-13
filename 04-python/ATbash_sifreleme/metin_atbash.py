
alfabe="abcçdefgğhıijklmnoöprsştuüvyz"

import time
import string
import codecs
baslangıc=time.time()
with codecs.open("metin.txt","r",encoding="utf-8") as file:
  metin=file.read().lower()
for isaret in string.punctuation:
  metin=metin.replace(isaret,"")
sifreli_metin=""
for i in metin:
  if i in alfabe:
    konum=alfabe.index(i)
    ters_konum=len(alfabe)-konum-1
    sifreli_metin+=alfabe[ters_konum]
  else:
    sifreli_metin+=i
print(sifreli_metin)
with open("sifreli_metin","w",encoding="utf-8") as çıkış:
  b=çıkış.write(sifreli_metin)
  print(b)
bitis=time.time()
metin_sifreleme_sure=bitis-baslangıc
print(metin_sifreleme_sure)

baslangıc=time.time()
tekrar_metin=""
for i in sifreli_metin:
  if i in alfabe:
    konum=alfabe.index(i)
    ters_konum=len(alfabe)-konum-1
    tekrar_metin+=alfabe[ters_konum]
  else:
    tekrar_metin+=i
print(tekrar_metin)
bitis=time.time()
metni_çözme_sure=bitis-baslangıc
print(metni_çözme_sure)

baslangıc=time.time()
with open("tekrar_metin.txt","w",encoding="utf-8") as dosya:
  a=dosya.write(tekrar_metin)
  print(a)
bitis=time.time()
yeni_metin_olusturma_sure=bitis-baslangıc
print(yeni_metin_olusturma_sure)

with open("sonuç_rapor.txt","w",encoding="utf-8") as rapor:
  rapor.write("ATBASH ŞİFRELME İŞLEM RAPORU\n")
  rapor.write("İşlem türü: atbash şifreleme ve deşifreleme\n")
  rapor.write("Giriş dosyası: metin.txt\n")
  rapor.write("Şifrelenmiş metin dosyası: sifreli_metin.txt\n")
  rapor.write("Çıkış dosyası: tekrar_metin.txt\n")
  rapor.write(f"Metni okuyup şifrelme süresi:{metin_sifreleme_sure}\n")
  rapor.write(f"Şifreli metni deşifre edip okuma süresi:{metni_çözme_sure}\n")
  rapor.write(f"Deşifre edilen metni oluşturup yazma süresi:{yeni_metin_olusturma_sure}")

