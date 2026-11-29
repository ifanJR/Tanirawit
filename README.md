# Tanirawit - REST API Pemantau Budidaya Cabai

Tanirawit adalah REST API sederhana untuk memantau budidaya tanaman cabai, dari penanaman sampai panen. API menentukan fase tumbuh tanaman secara otomatis berdasarkan umurnya dan mencatat hasil panen dengan aturan validasi. Fokus utamanya cabai rawit, dengan dua jenis lain (keriting dan besar) untuk menunjukkan konsep OOP. Tersedia juga halaman web sederhana sebagai klien untuk API ini.

## Identitas Mahasiswa
- **Nama:** Ifan Ramadani
- **NIM:** 2371020011
- **Kelas:** 7B

## Tautan Pengumpulan
- **Repositori GitHub:** https://github.com/ifanJR/Tanirawit
- **Video Tutorial (Google Drive):** *(akan ditambahkan)*

## Teknologi
- Python 3.12
- Flask (REST API, format JSON)
- HTML, CSS, dan JavaScript murni untuk halaman web
- Docker

## Struktur Proyek
```
Tanirawit/
├── app.py            # Endpoint API dan error handling
├── models.py         # Class Cabai dan turunannya (OOP)
├── static/
│   └── index.html    # Halaman web (klien API)
├── requirements.txt  # Daftar library
├── Dockerfile        # Konfigurasi container
├── .dockerignore
├── .gitignore
└── README.md
```

## Penerapan OOP
| Pilar | Penerapan |
|---|---|
| Encapsulation | Atribut private (`__umur_hari`, `__tinggi_cm`, `__total_panen_kg`) dengan setter yang memvalidasi nilai |
| Inheritance | `CabaiRawit`, `CabaiKeriting`, dan `CabaiBesar` mewarisi class `Cabai` |
| Polymorphism | Method `estimasi_panen()` memberi hasil berbeda untuk tiap jenis |

## Fase Tumbuh
| Umur (hari) | Fase |
|---|---|
| 0 - 20 | bibit |
| 21 - 50 | vegetatif |
| 51 - 70 | berbunga |
| lebih dari 70 | berbuah |

Panen hanya bisa dicatat saat fase **berbuah**. Estimasi masa panen (rawit 95 hari, keriting 110 hari, besar 105 hari) adalah angka perkiraan.

## Cara Menjalankan

### 1. Secara lokal
```
pip install -r requirements.txt
python app.py
```
Buka `http://127.0.0.1:5000` untuk halaman web. API berjalan di alamat yang sama.

### 2. Dengan Docker
```
docker build -t tanirawit .
docker run -p 5000:5000 --name tanirawit-app tanirawit
```
Buka `http://127.0.0.1:5000`. Hentikan dengan `docker stop tanirawit-app`, hapus dengan `docker rm tanirawit-app`. Jika kode berubah, build ulang image sebelum menjalankan lagi.

## Daftar Endpoint
| Method | Endpoint | Fungsi | Status sukses | Status gagal |
|---|---|---|---|---|
| GET | `/` | Halaman web | 200 | - |
| GET | `/cabai` | Lihat semua tanaman | 200 | - |
| GET | `/cabai/<id>` | Lihat satu tanaman | 200 | 404 |
| POST | `/cabai` | Tambah tanaman | 201 | 400 |
| PUT | `/cabai/<id>` | Ubah umur dan/atau tinggi | 200 | 400, 404 |
| PUT | `/cabai/<id>/panen` | Catat hasil panen | 200 | 400, 404 |
| DELETE | `/cabai/<id>` | Hapus tanaman | 200 | 404 |

## Contoh Penggunaan
Contoh memakai `curl.exe` di PowerShell.

**Tambah tanaman**
```
curl.exe -X POST http://127.0.0.1:5000/cabai -H "Content-Type: application/json" -d '{\"jenis\":\"rawit\",\"umur_hari\":30,\"tinggi_cm\":25.5}'
```
Respons (201):
```json
{
  "estimasi_panen_hari": 95,
  "fase": "vegetatif",
  "id": 1,
  "jenis": "rawit",
  "tinggi_cm": 25.5,
  "total_panen_kg": 0.0,
  "umur_hari": 30
}
```

**Ubah umur dan tinggi**
```
curl.exe -X PUT http://127.0.0.1:5000/cabai/1 -H "Content-Type: application/json" -d '{\"umur_hari\":75,\"tinggi_cm\":60}'
```
Fase dan estimasi dihitung ulang otomatis. Total panen tidak berubah. Jika salah satu nilai tidak valid, tidak ada yang diubah.

**Catat panen**
```
curl.exe -X PUT http://127.0.0.1:5000/cabai/1/panen -H "Content-Type: application/json" -d '{\"berat_kg\":10}'
```

## Penanganan Error
Semua error dibalas dalam format JSON dengan status code yang sesuai.

| Skenario | Status | Pesan |
|---|---|---|
| ID tidak ditemukan | 404 | Tanaman dengan id ... tidak ditemukan |
| Body kosong atau bukan JSON | 400 | Body harus berupa JSON dan tidak boleh kosong |
| Jenis tidak diisi | 400 | jenis wajib diisi |
| Jenis tidak dikenal | 400 | jenis '...' tidak dikenal (disertai daftar jenis valid) |
| Umur atau tinggi tidak valid | 400 | umur_hari harus berupa bilangan bulat >= 0 |
| Ubah tanpa isian | 400 | Isi umur_hari atau tinggi_cm yang ingin diubah |
| Panen tanpa berat | 400 | berat_kg wajib diisi |
| Berat panen tidak valid | 400 | berat_kg harus lebih dari 0 |
| Panen saat belum berbuah | 400 | Tanaman masih fase ..., belum bisa dipanen |
| Endpoint tidak ada | 404 | Endpoint tidak ditemukan |

## Catatan
Data disimpan di memori, sehingga hilang saat server atau container dimatikan.
