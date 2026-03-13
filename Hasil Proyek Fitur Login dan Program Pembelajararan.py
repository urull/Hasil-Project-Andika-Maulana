print("## UJIAN PRAKTEK PEMROGRAMAN DASAR")
print("NAMA  : ANDIKA MAULANA")
print("KELAS : X TEL 8")

# Username dan Password untuk login
USERNAME = "andika_maulana"
PASSWORD = "smktelkomjakarta"

# List mata pelajaran
daftar_mata_pelajaran = {
    "senin": ["Upacara", "Olahraga dan jasmani", "Bahasa Indonesia", "Agama Islam"],
    "selasa": ["Rekayasa Teknologi", "Sentra PK", "Pancasila", "K3LH"],
    "rabu": ["IPAS", "P51", "Menpro", "Bimbingan Konsuling"],
    "kamis": ["Sejarah", "PBO", "Seni Budaya", "Pemrograman Dasar"],
    "jumat": ["Pembiasaan", "Informatika", "Matematika", "Bahasa Inggris"],
}

def login():
    max_attempts = 3
    attempts = 0

    while attempts < max_attempts:
        username = input("Masukkan Username: ")
        password = input("Masukkan Password: ")

        if username == USERNAME and password == PASSWORD:
            print("LOGIN BERHASIL!!!")
            return True
        else:
            attempts +=1
            print(f"Percobaan gagal. sisa {max_attempts - attempts} lagi, Silahkan coba kembali.")

    print("Terlalu banyak percobaan, Akses Di Tolak!!!")
    return False        

# Menjalankan program login jika berhasil.
if login():
    while True:
        print("\nPilih daftar mata pelajaran atau pilih 'keluar' jika ingin keluar: ")
        print("1. senin")
        print("2. selasa")
        print("3. rabu")
        print("4. kamis")
        print("5. jumat")
        pilihan_mapel = input ("Masukkan pilihan 1/2/3/4/5 atau 'keluar': ")

        if pilihan_mapel in ["1", "2", "3", "4", "5"]:
            jadwal_mapel = {
                "1": "senin",
                "2": "selasa",
                "3": "rabu",
                "4": "kamis",
                "5": "jumat",
            }[pilihan_mapel] 

            daftar_mapel = daftar_mata_pelajaran [jadwal_mapel]
            print(f"\nMata Pelajaran di hari {jadwal_mapel.capitalize()}:")
            for mapel in daftar_mapel: 
                print(f"- {mapel}")
        elif pilihan_mapel == "keluar":
            print("\nTerimakasih telah menggunakan program kami.")
            break
        
        else:
            print("pilihan tidak valid, silahkan coba kembali. ")

else:
    print("terlalu banyak percobaan, Akses di tutup.")