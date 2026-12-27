import random
import string

def sifre_olustur(uzunluk, buyuk_harf=True, rakam=True, ozel_karakter=True):
    karakter_havuzu = string.ascii_lowercase
    
    if buyuk_harf:
        karakter_havuzu += string.ascii_uppercase
    if rakam:
        karakter_havuzu += string.digits
    if ozel_karakter:
        karakter_havuzu += string.punctuation

    if len(karakter_havuzu) == 0:
        return "Hata: En az bir karakter türü seçmelisiniz."

    sifre = "".join(random.choice(karakter_havuzu) for _ in range(uzunluk))
    return sifre

def main():
    print("=== Güvenli Şifre Oluşturucu ===")
    
    try:
        uzunluk = int(input("Şifre uzunluğu kaç karakter olsun? (Örn: 12): "))
        if uzunluk < 4:
            print("Güvenlik için en az 4 karakter girmelisiniz.")
            return
    except ValueError:
        print("Lütfen geçerli bir sayı girin.")
        return

    buyuk = input("Büyük harf eklensin mi? (e/h): ").lower() == "e"
    rakam = input("Rakam eklensin mi? (e/h): ").lower() == "e"
    ozel = input("Özel karakter (!, ?, * vb.) eklensin mi? (e/h): ").lower() == "e"

    olusturulan_sifre = sifre_olustur(uzunluk, buyuk, rakam, ozel)
    print(f"\nOluşturulan Şifre: {olusturulan_sifre}")

if __name__ == "__main__":
    main()
