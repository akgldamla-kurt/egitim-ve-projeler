import time
import json
with open("girdi.json","r",encoding="utf-8") as file:
 veri=json.load(file)
 liste1=veri["liste1"]
 liste2=veri["liste2"]

 A=set(liste1)
 B=set(liste2)


 baslangıc=time.time()
 birlesim= A|B
 bitis=time.time()
 birlesim_sure=bitis-baslangıc
 print(birlesim)
 print(birlesim_sure)

 baslangıc=time.time()
 kesişim=A&B
 bitis=time.time()
 kesişim_sure=bitis-baslangıc
 print(kesişim)
 print(kesişim_sure)


 baslangıc=time.time()
 fark=A-B
 bitis=time.time()
 fark_sure=bitis-baslangıc
 print(fark)
 print(fark_sure)

 sonuc = {
   "birlesim":list(birlesim),
   "birlesim_sure":birlesim_sure,
   "kesişim":list(kesişim),
   "kesişim_sure":kesişim_sure,
   "fark":list(fark),
   "fark_sure":fark_sure
}

with open("çıktı.json","w",encoding="utf-8")as dosya:
 json.dump(sonuc,dosya,indent=4,ensure_ascii=False)
 