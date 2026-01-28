from flask import Flask, jsonify, request

app = Flask(__name__)

data_barang = []

@app.route("/barang", methods=["GET"])
def get_barang():
    return jsonify(data_barang)

@app.route("/barang", methods=["POST"])
def tambah_barang():
    data = request.json
    data_barang.append(data)
    return jsonify({"message": "Barang ditambahkan"})

if __name__ == "__main__":
    app.run(debug=True)
