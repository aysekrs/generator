# generator.py
# Kullanıcıdan uzunluk alır, rastgele bir şifre üretir.

import random
import string

def sifre_uret(uzunluk=12):
    karakterler = string.ascii_letters + string.digits + string.punctuation
    return ''.join(random.choice(karakterler) for _ in range(uzunluk))

print("Şifre Üretici")
try:
    uzunluk = int(input("Şifre uzunluğunu girin (varsayılan 12): ") or 12)
    sifre = sifre_uret(uzunluk)
    print(f"Üretilen şifre: {sifre}")
except ValueError:
    print("Hata")
