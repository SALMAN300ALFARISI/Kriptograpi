import hashlib

# ==========================================
# PROGRAM CEK PERUBAHAN DATA PROFIL USER
# MENGGUNAKAN MD5
# ==========================================

def buat_hash(data):
    return hashlib.md5(data.encode()).hexdigest()


print("==========================================")
print("   SISTEM CEK INTEGRITAS DATA USER")
print("==========================================")

# INPUT DATA AWAL
print("\nInput Data Profil Awal")
nama1 = input("Nama       : ")
email1 = input("Email      : ")
hp1 = input("Nomor HP   : ")

# Menggabungkan data
data_awal = nama1 + email1 + hp1

# Membuat hash awal
hash_awal = buat_hash(data_awal)

print("\n=== HASH DATA AWAL ===")
print("Hash MD5 :", hash_awal)

# INPUT DATA BARU
print("\nInput Data Profil Baru")
nama2 = input("Nama       : ")
email2 = input("Email      : ")
hp2 = input("Nomor HP   : ")

# Menggabungkan data baru
data_baru = nama2 + email2 + hp2

# Membuat hash baru
hash_baru = buat_hash(data_baru)

# MENAMPILKAN HASH
print("\n=== HASIL PERBANDINGAN HASH ===")
print("Hash Lama :", hash_awal)
print("Hash Baru :", hash_baru)

# CEK PERUBAHAN DATA
print("\n=== STATUS DATA ===")

if hash_awal == hash_baru:
    print("Data tidak berubah")
    print("Integritas data masih terjaga")
else:
    print("Data telah berubah")
    print("Terdapat modifikasi pada data profil user")

    print("\nPerubahan Data:")
    
    if nama1 != nama2:
        print(f"- Nama : {nama1} -> {nama2}")

    if email1 != email2:
        print(f"- Email : {email1} -> {email2}")

    if hp1 != hp2:
        print(f"- Nomor HP : {hp1} -> {hp2}")

print("\nProgram selesai")
print("MD5 digunakan untuk checksum data")