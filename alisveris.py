#-*- coding: utf-8 -*-
"""
Gelişmiş market alışveriş takip sistemi
-ürün ekleme,listeleme,güncelleme özellikleri
-otomatik ortalama fiyat hesaplama
-detaylı raporlama

"""
urunler={
    "miktar":[],
    "isim":[],
    "birim":[],
    "fiyat":[]
}
toplam_tutar=0.0
#market fiyatları
VERI_SETI = {
    "toz şeker": {
        "bor şeker": 184.0,
        "türk şeker": 219.35,
        "torku": 349.0
    },
    "yumurta": {
        "cp": 77.99,
        "kumbasar": 94.25,
        "gezen": 188.25
    },
    "süt": {
        "içim süt": 29.0,
        "yörüksüt": 29.95,
        "pınar süt": 40.99
    },
    "domates": {"ortalama": 36.90},
    "patates": {"ortalama": 11.95},
    "soğan": {"ortalama": 9.95},
    "yoğurt": {
        "süzme yoğurt": 86.95,
        "normal yoğurt": 65.00
    },
    "tuvalet kağıdı": {"selpak": 369.95},
    "ayçiçek yağı": {"orkide": 399.95},
    "su": {"erikli": 10.0},
    "zeytin": {
        "marmarabirlik": 125.00,
        "komili": 139.90,
        "fora": 115.50
    },
    "peynir": {
        "ezine": 160.00,
        "tulum peyniri": 195.00,
        "labne": 55.00
    },
    "makarna": {
        "filiz": 22.50,
        "barilla": 28.00,
        "pastavilla": 25.90
    }
}
def sayi_mi(deger):
    """içine girilen değerin sayı olup olmadığını kontrol eder"""
    try:
        float(deger)
        return True
    except ValueError:
        return False
def ortalama_deger_hesapla(urun_adi):
    """ürünün ortalama fiyatını hesaplar"""
    urun_adi=urun_adi.lower().strip()
    if urun_adi in VERI_SETI:
        urun_cesidi=VERI_SETI[urun_adi]
        if "ortalama" in urun_cesidi:
            return urun_cesidi["ortalama"]
        return sum(urun_cesidi.values())/len(urun_cesidi)
    return None
def miktar_ayristir(deger):
    """kullanıcının girdiği miktarı ayrıştırır (2 kg->2.0)"""
    try:
        return float(''.join(c for c in deger if c.isdigit() or c=='.'))
    except:
        return None
def urun_ekle():
    """kullanıcıdan yeni ürün alır"""
    global toplam_tutar
    while True:
        urun_adi=input("ürün adını girin:\n").strip()
        if not urun_adi:
            print("ürün adı boş olamaz geçerli bir ürün girin.")
            continue
        miktar=input("ürünün miktarını girin:\n").strip()
        urun_miktar=miktar_ayristir(miktar)
        if urun_miktar is None:
            print("ürün miktarı boş olamaz geçerli bir değer girin.")
            continue
        birim=input("birim girin(kg-litre-adet):\n").strip() or "adet"
        #ürün fiyatı belirleme
        while True:
            fiyat=input("ürünün fiyatını girin(eğer boş bırakırsanız veri setinden bulunur):\n").strip()
            if fiyat:
                if sayi_mi(fiyat):
                    urun_fiyati=float(fiyat)
                    continue
                print("geçerli bir fiyat giriniz.")
            else:
                ortalama=ortalama_deger_hesapla(urun_adi)
                if ortalama is not None:
                    print(f"ortalama fiyat:{ortalama:.2f}")
                    urun_fiyati=ortalama
                    break
                print("bu ürün veri setinde yok.Fiyat giriniz")
                continue
        #listelere ekle
        urunler["isim"].append(urun_adi)
        urunler["birim"].append(birim)
        urunler["fiyat"].append(urun_fiyati)
        urunler["miktar"].append(urun_miktar)
        toplam_tutar+=urun_miktar*urun_fiyati
        print(f"\n✔️ Ürün eklendi:{urun_miktar} {birim} {urun_adi}-{urun_fiyati:.2f}TL")
        print(f"📊 Toplam Tutar:{toplam_tutar:.2f}TL\n")
        break
def urun_listele():
    """ürünleri listeler"""
    if not urunler["isim"]:
        print("\n alışveriş listeniz boş")
        return
    print("\n"+"="*65)
    print(" "*20+"🛒 ALIŞVERİŞ LİSTESİ")
    print("="*65)
    print(f"{'No':<3} | {'Ürün Adı':<15} | {'Miktar':<8} | {'Fiyat':<10} | {'Toplam':<10}")
    print("-"*65)
    for i in range(len(urunler["isim"])):
        urun_toplam=urunler["miktar"][i]*urunler["fiyat"][i]
        print(f"{i+1:<3} | {urunler['isim'][i]:<15} | {urunler['miktar'][i]:<5.2f} | {urunler['birim'][i]:<2} |"
              f"{urunler['fiyat'][i]:<8.2f} TL | {urun_toplam:<8.2f} TL")
    print("="*65)
    print(f"GENEL TOPLAM:{toplam_tutar:.2f} TL".rjust(55))
    print("="*65+"\n")
def urun_guncelle():
    """ürünleri gunceller"""
    global toplam_tutar
    urun_listele()
    if not urunler["isim"]:
        return
    while True:
        try:
            urun_no=int(input("güncellemek istediğiniz ürünün numarasını giriniz:(0->iptal)\n"))-1
            if urun_no==-1:
                return
            if 0<=urun_no<len(urunler["isim"]):
                break
            print(f"geçersiz numara 1-{len(urunler['isim'])} arasında bir sayı giriniz.")
        except ValueError:
            print("sayısal bir değer giriniz")
    urun=urun_no
    toplam_tutar-=urunler["miktar"][urun]*urunler["fiyat"][urun]
    print(f"Güncellenecek ürün:{urunler['isim'][urun]}")
    yeni_ad=input("güncellenecek ürünün ismini giriniz:\n").strip()
    if yeni_ad:
        urunler["isim"][urun]=yeni_ad
    while True:
        yeni_miktar=input("güncellenecek miktarı giriniz:\n").strip()
        if not yeni_miktar:
            break
        miktar=miktar_ayristir(yeni_miktar)
        if miktar is not None and miktar>0:
            urunler["miktar"][urun]=miktar
            break
        print("lütfen pozitif bir sayı giriniz.")
    yeni_birim=input("güncellenecek birimi giriniz:\n").strip()
    if yeni_birim:
        urunler["birim"][urun]=yeni_birim
    while True:
        yeni_fiyat=input("güncellenecek fiyatı giriniz (eğer fiyat girmezseniz veri setinden bulunur)\n").strip()
        if not yeni_fiyat:
            ortalama=ortalama_deger_hesapla(urunler["isim"][urun])
            if ortalama is not None:
                urunler["fiyat"][urun]=ortalama
                break
            print("bu ürün veri setinde yok fiyarını siz girmelisiniz")
            continue

            
        if sayi_mi(yeni_fiyat) and float(yeni_fiyat)>0:
            urunler["fiyat"][urun]=float(yeni_fiyat)
            break
        print("geçersiz giriş")
    toplam_tutar+=urunler["fiyat"][urun]*urunler["miktar"][urun]
    print(f"ürün güncellendi.Yeni toplam{toplam_tutar:.2f} TL\n")
def main():
    """ana program döngüsü"""
    print("\n"+"=*50")
    print("MARKET ALIŞVERİŞ TAKİP SİSTEMİ".center(50))
    print("="*50)
    while True:
        print("\nANA MENÜ")
        print("1. Ürün Ekle")
        print("2. Listeyi Göster")
        print("3. Ürün Güncelle")
        print("4. Çıkış")
        
        secim = int(input("Seçiminiz (1-4): ").strip())
        if secim==1:
            urun_ekle()
        elif secim==2:
            urun_guncelle()
        elif secim==3:
            urun_listele()
        elif secim==4:
            print("\nÇıkış yapılıyor...")
            print(f"Son toplam tutar: {toplam_tutar:.2f} TL")
            print("İyi günler dileriz!\n")
            break
        else:
            print("geçersiz giriş")
if __name__ =="__main__":
    main()