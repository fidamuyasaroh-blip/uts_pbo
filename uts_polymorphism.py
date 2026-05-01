# --- POLYMORFISME (Overriding Method) ---

# Kelas Induk untuk mendefinisikan struktur dasar perhitungan
class AlatPertanian:
    def __init__(self, id, nama, stok, hargaSewa):
        self.id = id                      # Inisialisasi ID alat
        self.nama = nama                  # Inisialisasi Nama alat
        self.stok = stok                  # Inisialisasi jumlah Stok
        self.hargaSewaPerHari = hargaSewa # Inisialisasi harga sewa per hari

    # Method dasar yang akan dikembangkan (override) oleh kelas anak
    def hitungBiaya(self, hari):
        return self.hargaSewaPerHari * hari # Perhitungan standar: Harga x Hari

# Subclass Alat Berat dengan aturan biaya tambahan
class AlatBerat(AlatPertanian):
    def __init__(self, id, nama, stok, harga, kapasitas):
        super().__init__(id, nama, stok, harga) # Mengambil constructor induk
        self.kapasitasMesin = kapasitas           # Menambah atribut kapasitas

    # POLIMORFISME: Mengubah logika hitungBiaya khusus untuk Alat Berat
    def hitungBiaya(self, hari):
        biayaOperator = 100000 # Ketetapan biaya tambahan jasa operator
        # Menggunakan super() untuk mengambil hasil hitung dasar lalu ditambah biaya operator
        total = super().hitungBiaya(hari) + biayaOperator
        return f"Total Sewa {self.nama} (Berat) selama {hari} hari: Rp {total}"

# Subclass Alat Tangan dengan aturan diskon khusus
class AlatTangan(AlatPertanian):
    def __init__(self, id, nama, stok, harga, bahan):
        super().__init__(id, nama, stok, harga) # Mengambil atribut dasar
        self.bahanGagang = bahan                  # Atribut bahan gagang

    # POLIMORFISME: Mengubah logika hitungBiaya dengan sistem diskon
    def hitungBiaya(self, hari):
        base_cost = super().hitungBiaya(hari) # Hitung harga normal dulu
        # Jika sewa lebih dari 7 hari, berikan diskon 10% (0.9)
        if hari > 7:
            total = base_cost * 0.9  # Implementasi diskon 10%
        else:
            total = base_cost         # Harga tetap jika <= 7 hari
        return f"Total Sewa {self.nama} (Tangan) selama {hari} hari: Rp {total}"

# Subclass Alat Digital dengan aturan biaya sistem
class AlatDigital(AlatPertanian):
    def __init__(self, id, nama, stok, harga, sensor):
        super().__init__(id, nama, stok, harga) # Konstruksi dasar
        self.jenisSensor = sensor                 # Atribut tipe sensor

    # POLIMORFISME: Mengubah logika hitungBiaya dengan biaya layanan cloud
    def hitungBiaya(self, hari):
        biayaCloud = 25000 # Ketetapan biaya pemeliharaan sistem/sensor
        # Menjumlahkan biaya sewa dasar dengan biaya cloud
        total = super().hitungBiaya(hari) + biayaCloud
        return f"Total Sewa {self.nama} (Digital) selama {hari} hari: Rp {total}"

# --- PROSES EKSEKUSI ---
# Membuat objek-objek alat pertanian
alat1 = AlatBerat("AB01", "Traktor", 5, 200000, "5000 CC")
alat2 = AlatDigital("AD01", "Drone", 2, 150000, "LiDAR")
alat3 = AlatTangan("AT01", "Cangkul", 10, 20000, "Kayu")

# Menampilkan hasil Polimorfisme (Satu nama method, banyak hasil perhitungan)
print(alat1.hitungBiaya(3))  # Memanggil versi AlatBerat (Sewa + Operator)
print(alat2.hitungBiaya(2))  # Memanggil versi AlatDigital (Sewa + Cloud)
print(alat3.hitungBiaya(10)) # Memanggil versi AlatTangan (Sewa + Diskon)