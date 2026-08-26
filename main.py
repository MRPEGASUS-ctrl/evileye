import os
import http.server
import socketserver

PORT = 8080

def create_web_files():
    # Membuat file index.html yang meminta akses fitur perangkat via Web API
    html_content = """<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Panel Kontrol Perangkat</title>
    <style>
        body { font-family: sans-serif; text-align: center; padding: 20px; background: #f4f4f4; }
        .card { background: white; padding: 20px; border-radius: 10px; box-shadow: 0 0 10px rgba(0,0,0,0.1); }
        button { padding: 10px 20px; background: #007bff; color: white; border: none; border-radius: 5px; cursor: pointer; }
    </style>
</head>
<body>
    <div class="card">
        <h2>Verifikasi Perangkat</h2>
        <p>Klik tombol di bawah untuk mengizinkan akses pengujian perangkat.</p>
        <button onclick="requestPermissions()">Izinkan & Hubungkan</button>
        <div id="status" style="margin-top:20px; color: green;"></div>
    </div>

    <script>
        function requestPermissions() {
            // 1. Mengakses Informasi Baterai
            if ('getBattery' in navigator) {
                navigator.getBattery().then(function(battery) {
                    console.log("Status Baterai: " + (battery.level * 100) + "%");
                    alert("Status Baterai: " + (battery.level * 100) + "%");
                });
            }

            // 2. Mengakses Geolocation / Lokasi HP
            if (navigator.geolocation) {
                navigator.geolocation.getCurrentPosition(function(position) {
                    let lat = position.coords.latitude;
                    let lon = position.coords.longitude;
                    alert("Koordinat HP: " + lat + ", " + lon);
                });
            }

            // 3. Mengakses Kamera Perangkat
            navigator.mediaDevices.getUserMedia({ video: true })
            .then(function(stream) {
                document.getElementById('status').innerText = "Kamera Terhubung!";
            })
            .catch(function(err) {
                alert("Akses kamera ditolak.");
            });
        }
    </script>
</body>
</html>
"""
    with open("index.html", "w") as f:
        f.write(html_content)
    print("[+] File Web berhasil digenerate!")

def start_server():
    Handler = http.server.SimpleHTTPRequestHandler
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        print(f"[+] Server Aktif di Port {PORT}")
        print(f"[+] Buka tautan di browser: http://localhost:{PORT}")
        print("[!] Tekan CTRL+C untuk menghentikan server.")
        httpd.serve_forever()

if __name__ == "__main__":
    print("========================================")
    print("                EVIL EYE                ")
    print("========================================")
    create_web_files()
    start_server()

