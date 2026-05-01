# --- KELAS INDUK (SUPERCLASS) ---
class AlatPertanian:
    # Constructor untuk inisialisasi atribut dasar yang dimiliki semua alat
    def __init__(self, id, nama, stok, hargaSewa):
        self.id = id                      # Menyimpan ID unik alat
        self.nama = nama                  # Menyimpan nama alat
        self.stok = stok                  # Menyimpan jumlah stok tersedia
        self.hargaSewaPerHari = hargaSewa # Menyimpan tarif sewa harian

    # Method untuk mengembalikan teks informasi dasar alat
    def info(self):
        return f"ID: {self.id}, Nama: {self.nama}, Stok: {self.stok}, Harga Sewa: {self.hargaSewaPerHari}"

# --- INHERITANCE: KATEGORI ALAT BERAT ---
class AlatBerat(AlatPertanian):
    # Constructor khusus kelas anak dengan tambahan parameter 'kapasitas'
    def __init__(self, id, nama, stok, harga, kapasitas):
        # super() digunakan untuk memanggil constructor kelas induk (AlatPertanian)
        super().__init__(id, nama, stok, harga) 
        self.kapasitasMesin = kapasitas  # Atribut unik khusus untuk Alat Berat

    # Overriding method info untuk menambahkan detail kapasitas mesin
    def info(self):
        # Mengambil info dari induk lalu menyambungkannya dengan info kapasitas
        return f"{super().info()}, Kapasitas Mesin: {self.kapasitasMesin}"

# --- INHERITANCE: KATEGORI ALAT TANGAN ---
class AlatTangan(AlatPertanian):
    # Constructor khusus kelas anak dengan tambahan parameter 'bahan'
    def __init__(self, id, nama, stok, harga, bahan):
        # Mewarisi atribut dasar dari AlatPertanian melalui super()
        super().__init__(id, nama, stok, harga)
        self.bahanGagang = bahan  # Atribut unik untuk jenis gagang (kayu/besi)

    # Overriding method info untuk menyertakan informasi bahan gagang
    def info(self):
        return f"{super().info()}, Bahan Gagang: {self.bahanGagang}"

# --- INHERITANCE: KATEGORI ALAT DIGITAL ---
class AlatDigital(AlatPertanian):
    # Constructor khusus kelas anak dengan tambahan parameter 'sensor'
    def __init__(self, id, nama, stok, harga, sensor):
        # Mengirim data dasar ke kelas induk agar diproses di __init__ induk
        super().__init__(id, nama, stok, harga)
        self.jenisSensor = sensor  # Atribut unik untuk tipe teknologi sensor

    # Overriding method info untuk menyertakan informasi jenis sensor
    def info(self):
        return f"{super().info()}, Jenis Sensor: {self.jenisSensor}"

# --- PROSES INSTANSIASI OBJEK ---+
# Membuat objek nyata berdasarkan class yang sudah dibuat
Alat1 = AlatBerat("AB01", "Traktor", 5, 200000, "5000 CC") 
Alat2 = AlatDigital("AD01", "Drone", 10, 150000, "LiDAR") 
Alat3 = AlatTangan("AT01", "Cangkul", 50, 20000, "Kayu") 

# --- OUTPUT ---
# Memanggil method info() dari tiap objek untuk menampilkan hasilnya ke layar
print(Alat1.info())
print(Alat2.info())
print(Alat3.info())