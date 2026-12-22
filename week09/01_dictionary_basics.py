product = {"code": "P-101",
           "name": "Notebook",
           "price": 75.0}
print(product["name"])
product["stock"] = 12
product["price"] = 80.0
print(product)

ogrenci = {
    "ad": "Ayse",
    "numara": 2657125,
    "bolum": "YBS",
    "ortalama": 2.91
}

ayarlar = dict {
    "tema": "koyu",
    "dil": "tr",
    "bildirim": "True"
}


ders_kredileri = {"YBS101": 4, "YBS203": 3, "YBS305": 5}
for kod in ders_kredileri:
    print(kod)
    for kredi in ders_kredileri.values():
        print(kredi)
for kod, kredi in ders_kredileri.items():
    print(f"{kod} dersinin kredisi: {kredi}")

    anahtarlar = ders_kredileri.keys()
    ders_kredileri["YBS401"] = 4
    print(anahtarlar)

