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


if __name__ == "__main__":
    # Blok uji sederhana, hanya jalan jika file ini dijalankan langsung
    daftar = [CabaiRawit(1, 30, 25.5), CabaiKeriting(2, 60, 40), CabaiBesar(3, 90, 55.2)]
    for cabai in daftar:
        print(cabai.to_dict())

    try:
        CabaiRawit(4, -5, 10)
    except ValueError as e:
        print("Error:", e)