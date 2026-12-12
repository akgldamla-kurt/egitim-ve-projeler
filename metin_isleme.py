import string
import time
import codecs
with codecs.open("ornek_metin.txt","r",encoding="utf-8") as file:
  a=file.read()
  orijinal=a
  baslangıc=time.time()
  cumle_sayisi=a.count(".")+a.count("?")+a.count("!")
  print("Cümle sayısı:",cumle_sayisi)
  bitis=time.time()
  cumle_sayısı_sure=bitis-baslangıc
  print(cumle_sayısı_sure)
  a=a.lower()
  for isaret in string.punctuation:
    a=a.replace(isaret,"")
print(a)
baslangıc=time.time()
kelimeler=a.split()
print("Toplam kelime sayısı:",len(kelimeler))
bitis=time.time()
kelime_sayısı_sure=bitis-baslangıc
print(kelime_sayısı_sure)
baslangıc=time.time()
sayac={}
for i in kelimeler:
  if i in sayac:
    sayac[i]+=1
  else:
    sayac[i]=1
en_cok=max(sayac.values())
for i in kelimeler:
  if sayac[i]==en_cok:
    print("En sık kullanılan kelime:",i,",",en_cok,"kez")
    break
bitis=time.time()
en_sık_kullanılan_kelime_sure=bitis-baslangıc
print(en_sık_kullanılan_kelime_sure)

baslangıc=time.time()
aranan=input("Lütfen aramak istediğiniz kelimeyi yazınız:").lower()
if aranan in sayac:
  print(aranan,"kelimesi metinde",sayac[aranan],"kez geçiyor")

  cevap=input("Bu kelime değiştirilsin mi?e/h:").lower()
  if cevap =="e":
     yeni=input("Yeni kelime:")
     yeni_metin=orijinal.replace(aranan,yeni)
     with open("guncel_metin.txt","w",encoding="utf-8") as dosya:
       dosya.write(yeni_metin)
       print(sayac[aranan],"kelime başarıyla değiştirildi")
else:
     print("kelime bulunamadı")

bitis=time.time()
kelime_degiştirme_sure=bitis-baslangıc
print(kelime_degiştirme_sure)

with open("operation_report.txt","w",encoding="utf-8") as rapor:
  rapor.write("METİN ANALİZ RAPORU\n")
  rapor.write(f"Cümle sayısı:{cumle_sayisi}]\n")
  rapor.write(f"Cümle sayısı süresi:{cumle_sayısı_sure}\n")
  rapor.write(f"Toplam kelime sayısı: {len(kelimeler)} \n")
  rapor.write(f"kelime sayısıs süresi:{kelime_sayısı_sure}\n")
  rapor.write(f"en sık kullanılan kelime:{i}\n")
  rapor.write(f"en sık kullanılan kelime süre:{en_sık_kullanılan_kelime_sure}\n")
  rapor.write(f"aranan kelime:{aranan}\n")
  rapor.write(f"kelime arayıp değiştirme süresi:{kelime_degiştirme_sure}\n")
