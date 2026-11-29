class Cabai:
    """Class induk untuk semua jenis tanaman cabai."""

    JENIS = "cabai"

    def __init__(self, id, umur_hari, tinggi_cm):
        self.id = id
        # Atribut private (Encapsulation)
        self.__umur_hari = 0
        self.__tinggi_cm = 0.0
        self.__total_panen_kg = 0.0
        # Diisi lewat setter agar nilainya divalidasi
        self.umur_hari = umur_hari
        self.tinggi_cm = tinggi_cm

    @property
    def umur_hari(self):
        return self.__umur_hari

    @umur_hari.setter
    def umur_hari(self, nilai):
        if isinstance(nilai, bool) or not isinstance(nilai, int) or nilai < 0:
            raise ValueError("umur_hari harus berupa bilangan bulat >= 0")
        self.__umur_hari = nilai

    @property
    def tinggi_cm(self):
        return self.__tinggi_cm

    @tinggi_cm.setter
    def tinggi_cm(self, nilai):
        if isinstance(nilai, bool) or not isinstance(nilai, (int, float)) or nilai < 0:
            raise ValueError("tinggi_cm harus berupa angka >= 0")
        self.__tinggi_cm = float(nilai)

    @property
    def total_panen_kg(self):
        # Hanya bisa dibaca dari luar class
        return self.__total_panen_kg

    def cek_fase(self):
        """Tentukan fase tumbuh berdasarkan umur tanaman (percabangan)."""
        if self.umur_hari <= 20:
            return "bibit"
        elif self.umur_hari <= 50:
            return "vegetatif"
        elif self.umur_hari <= 70:
            return "berbunga"
        else:
            return "berbuah"

    def catat_panen(self, berat_kg):
        """Tambahkan hasil panen setelah melewati tiga validasi."""
        if isinstance(berat_kg, bool) or not isinstance(berat_kg, (int, float)):
            raise ValueError("berat_kg harus berupa angka")
        if berat_kg <= 0:
            raise ValueError("berat_kg harus lebih dari 0")
        if self.cek_fase() != "berbuah":
            raise ValueError(
                f"Tanaman masih fase {self.cek_fase()}, belum bisa dipanen"
            )
        self.__total_panen_kg += berat_kg

    def perbarui(self, umur_hari=None, tinggi_cm=None):
        """Ubah umur dan/atau tinggi. Jika salah satu tidak valid, tidak ada yang berubah."""
        umur_lama = self.umur_hari
        tinggi_lama = self.tinggi_cm
        try:
            if umur_hari is not None:
                self.umur_hari = umur_hari
            if tinggi_cm is not None:
                self.tinggi_cm = tinggi_cm
        except ValueError:
            # Kembalikan ke nilai semula, lalu teruskan error ke pemanggil
            self.umur_hari = umur_lama
            self.tinggi_cm = tinggi_lama
            raise

    def estimasi_panen(self):
        """Estimasi umur panen (hari). Akan di-override tiap jenis."""
        return 100

    def to_dict(self):
        """Ubah objek menjadi dictionary agar bisa dijadikan JSON."""
        return {
            "id": self.id,
            "jenis": self.JENIS,
            "umur_hari": self.umur_hari,
            "tinggi_cm": self.tinggi_cm,
            "fase": self.cek_fase(),
            "estimasi_panen_hari": self.estimasi_panen(),
            "total_panen_kg": self.total_panen_kg,
        }


class CabaiRawit(Cabai):
    JENIS = "rawit"

    def estimasi_panen(self):
        return 95


class CabaiKeriting(Cabai):
    JENIS = "keriting"

    def estimasi_panen(self):
        return 110


class CabaiBesar(Cabai):
    JENIS = "besar"

    def estimasi_panen(self):
        return 105


def hitung_total_panen(daftar):
    """Jumlahkan total panen semua tanaman dalam list (perulangan)."""
    total = 0.0
    for cabai in daftar:
        total += cabai.total_panen_kg
    return total


if __name__ == "__main__":
    # Blok uji sederhana, hanya jalan jika file ini dijalankan langsung
    daftar = [CabaiRawit(1, 30, 25.5), CabaiKeriting(2, 60, 40), CabaiBesar(3, 90, 55.2)]
    for cabai in daftar:
        print(cabai.to_dict())

    print("--- Uji catat panen ---")
    daftar[2].catat_panen(12.5)
    daftar[2].catat_panen(7.5)
    print("Total panen cabai besar:", daftar[2].total_panen_kg)

    percobaan = [
        (daftar[0], 5),      # masih fase vegetatif
        (daftar[2], -3),     # berat negatif
        (daftar[2], "abc"),  # tipe data salah
    ]
    for cabai, berat in percobaan:
        try:
            cabai.catat_panen(berat)
        except ValueError as e:
            print("Error:", e)

    print("Total panen semua tanaman:", hitung_total_panen(daftar))