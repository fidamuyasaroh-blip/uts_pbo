# --- ENKAPSULASI (Data Hiding & Protection) ---

# Class Petani untuk mendemonstrasikan proteksi data identitas
class Petani:
    def __init__(self, nama_petani):
        # Menggunakan double underscore (__) untuk membuat atribut menjadi 'Private'
        # Atribut ini tidak bisa diakses langsung dari luar class
        self.__nik_petani = None 
        self.nama_petani = nama_petani # Atribut 'Public' yang bisa diakses bebas

    # Method Setter: Berfungsi sebagai gerbang untuk mengisi data private dengan validasi
    def set_nik(self, nik):
        # Validasi keamanan: Memastikan NIK yang dimasukkan tepat 16 digit
        if len(nik) == 16:
            self.__nik_petani = nik  
        else:
            # Memberikan peringatan jika data tidak sesuai kriteria
            print("Peringatan: NIK harus 16 digit!")

    # Method Getter: Berfungsi untuk mengambil data private dengan format yang aman
    def get_info_petani(self):
        # Cek apakah NIK sudah diisi atau belum
        if self.__nik_petani:
            # Implementasi masking: Menyembunyikan 12 digit pertama NIK demi privasi
            masked_nik = "XXXXXXXXXXXX" + self.__nik_petani[12:]
            return f"Petani: {self.nama_petani} | NIK: {masked_nik}"
        return f"Petani: {self.nama_petani} | NIK: Belum diatur"

# Class TransaksiPeminjaman untuk proteksi status keuangan
class TransaksiPeminjaman:
    def __init__(self, total_bayar=0.0):
        # Menyembunyikan status pembayaran agar tidak bisa diubah sembarangan
        self.__is_lunas = False  
        self.__total_bayar = total_bayar # Menyembunyikan nominal biaya

    # Method untuk mengubah data private melalui otorisasi kode admin
    def konfirmasi_bayar(self, kode_admin):
        # Hanya admin dengan kode benar yang bisa mengubah status menjadi LUNAS
        if kode_admin == "ADMIN123":
            self.__is_lunas = True
            return "Konfirmasi Berhasil: Status diperbarui menjadi LUNAS."
        return "Konfirmasi Gagal: Kode Admin Salah!"

    # Method untuk menampilkan status transaksi ke user (Read-only access)
    def get_status_transaksi(self):
        # Mengonversi nilai boolean (True/False) menjadi teks yang mudah dipahami
        status = "LUNAS" if self.__is_lunas else "BELUM LUNAS"
        return f"Total Biaya: Rp {self.__total_bayar} | Status: {status}"

# --- PROSES EKSEKUSI ---

# Membuat objek petani baru
petani1 = Petani("Bapak Aruna")
# Mencoba memasukkan NIK melalui method setter
petani1.set_nik("3515012345678901")

# Membuat objek transaksi dengan nominal tertentu
transaksi1 = TransaksiPeminjaman(700000)

# Menampilkan informasi hasil enkapsulasi (data rahasia tetap terlindungi)
print(petani1.get_info_petani())       # Menampilkan info petani dengan NIK tersensor
print(transaksi1.get_status_transaksi()) # Menampilkan status awal (Belum Lunas)

# Simulasi proses konfirmasi pembayaran oleh admin
print(transaksi1.konfirmasi_bayar("ADMIN123")) 
# Menampilkan status akhir setelah konfirmasi
print(transaksi1.get_status_transaksi())