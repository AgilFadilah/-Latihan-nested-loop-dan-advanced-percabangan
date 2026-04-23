belanja=int(input("Masukkan total belanja:"))
ongkir=int(input("Ongkir:"))
member=input("Status member(Yes/No):")
hari=input("Hari:")
if belanja >= 400000:
    diskon_ongkir = 100/100
    print("Anda mendapatkan diskon 100%")

elif belanja >= 200000:
    diskon_ongkir = 7/100
    print("Anda Mendapatkan diskon 7%")

elif belanja >= 100000:
    diskon_ongkir = 5/100
    print("Anda mendapatkan diskon 5%")

else: 
    diskon_ongkir=0
    print("Anda tidak mendapatkan diskon")

total_ongkir = ongkir-(ongkir*diskon_ongkir)
print("Total Ongkir:", total_ongkir)

if belanja >= 300000:
    cashback = 10/100
    print("Dapat Cashback 10%")

elif belanja >= 200000:
    cashback = 7/100

elif belanja >= 100000:
    cashback = 5/100

else:
    cashback = 0
    print("teu menang cashback")

if member == "yes":
    cashback_pro = 5
    print("Cashback premium 5%")

else:
    cashback_pro = 0
    print("Manawi we ach")

if hari == "sabtu":
    cashback_hari = 3
    print("mendapatkan cashback 3%")

else:
    cashback_hari = 0
    print("mohon maaf tidak ada cashback hari")

total_cashback = cashback + cashback_pro + cashback_hari
if total_cashback <= 15:
    print("Cashback: ",total_cashback ,"%")

else:
    print("Anda mendapatkan total cashback 15% karena limit 15%")

