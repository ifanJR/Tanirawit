from flask import Flask, jsonify, request, send_from_directory
from models import CabaiRawit, CabaiKeriting, CabaiBesar

app = Flask(__name__)

# Dictionary: memetakan nama jenis ke class-nya
JENIS_CABAI = {
    "rawit": CabaiRawit,
    "keriting": CabaiKeriting,
    "besar": CabaiBesar,
}

# Penyimpanan sementara di memori (hilang saat server dimatikan)
daftar_cabai = []
id_berikutnya = 1


def cari_cabai(id):
    """Cari tanaman berdasarkan id, kembalikan None jika tidak ada."""
    for cabai in daftar_cabai:
        if cabai.id == id:
            return cabai
    return None


@app.route("/cabai", methods=["GET"])
def lihat_semua():
    hasil = [cabai.to_dict() for cabai in daftar_cabai]
    return jsonify(hasil), 200


@app.route("/cabai/<int:id>", methods=["GET"])
def lihat_satu(id):
    cabai = cari_cabai(id)
    if cabai is None:
        return jsonify({"error": f"Tanaman dengan id {id} tidak ditemukan"}), 404
    return jsonify(cabai.to_dict()), 200


@app.route("/cabai", methods=["POST"])
def tambah_cabai():
    global id_berikutnya

    data = request.get_json(silent=True)
    if not isinstance(data, dict) or not data:
        return jsonify({"error": "Body harus berupa JSON dan tidak boleh kosong"}), 400

    jenis = data.get("jenis")
    if not jenis:
        return jsonify({"error": "jenis wajib diisi"}), 400

    jenis = str(jenis).lower()
    if jenis not in JENIS_CABAI:
        return jsonify({
            "error": f"jenis '{jenis}' tidak dikenal",
            "jenis_valid": list(JENIS_CABAI.keys()),
        }), 400

    try:
        kelas = JENIS_CABAI[jenis]
        cabai = kelas(id_berikutnya, data.get("umur_hari", 0), data.get("tinggi_cm", 0))
    except ValueError as e:
        return jsonify({"error": str(e)}), 400

    daftar_cabai.append(cabai)
    id_berikutnya += 1
    return jsonify(cabai.to_dict()), 201


@app.route("/cabai/<int:id>", methods=["PUT"])
def ubah_cabai(id):
    cabai = cari_cabai(id)
    if cabai is None:
        return jsonify({"error": f"Tanaman dengan id {id} tidak ditemukan"}), 404

    data = request.get_json(silent=True)
    if not isinstance(data, dict) or all(
        data.get(k) is None for k in ("umur_hari", "tinggi_cm")
    ):
        return jsonify({"error": "Isi umur_hari atau tinggi_cm yang ingin diubah"}), 400

    try:
        cabai.perbarui(data.get("umur_hari"), data.get("tinggi_cm"))
    except ValueError as e:
        return jsonify({"error": str(e)}), 400

    return jsonify(cabai.to_dict()), 200


@app.route("/cabai/<int:id>/panen", methods=["PUT"])
def catat_panen(id):
    cabai = cari_cabai(id)
    if cabai is None:
        return jsonify({"error": f"Tanaman dengan id {id} tidak ditemukan"}), 404

    data = request.get_json(silent=True)
    if not isinstance(data, dict) or "berat_kg" not in data:
        return jsonify({"error": "berat_kg wajib diisi"}), 400

    try:
        cabai.catat_panen(data["berat_kg"])
    except ValueError as e:
        return jsonify({"error": str(e)}), 400

    return jsonify(cabai.to_dict()), 200


@app.route("/cabai/<int:id>", methods=["DELETE"])
def hapus_cabai(id):
    cabai = cari_cabai(id)
    if cabai is None:
        return jsonify({"error": f"Tanaman dengan id {id} tidak ditemukan"}), 404
    daftar_cabai.remove(cabai)
    return jsonify({"pesan": f"Tanaman dengan id {id} berhasil dihapus"}), 200


@app.route("/")
def halaman_utama():
    return send_from_directory("static", "index.html")


# Error handler global: semua error tetap dibalas dalam format JSON
@app.errorhandler(404)
def endpoint_tidak_ada(e):
    return jsonify({"error": "Endpoint tidak ditemukan"}), 404


@app.errorhandler(405)
def method_tidak_diizinkan(e):
    return jsonify({"error": "Method tidak diizinkan untuk endpoint ini"}), 405


@app.errorhandler(500)
def kesalahan_server(e):
    return jsonify({"error": "Terjadi kesalahan pada server"}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
