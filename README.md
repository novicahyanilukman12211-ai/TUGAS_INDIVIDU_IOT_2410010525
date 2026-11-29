
# TUGAS_INDIVIDU_IOT_2410010525

## Tugas Individu IoT - Monitoring Suhu dan Kontrol Aktuator MQTT

Repository ini merupakan dokumentasi hasil pengerjaan Tugas Individu mata kuliah **Internet of Things (IoT)**. Proyek ini membahas implementasi monitoring suhu dan kontrol aktuator menggunakan protokol komunikasi MQTT, platform Node-RED, dan program Python.

---

## Identitas Mahasiswa

| Keterangan | Informasi |
|---|---|
| Nama | Novi Cahyani |
| NIM | 2410010525 |
| Mata Kuliah | Internet of Things (IoT) |
| Topik | Monitoring Suhu dan Kontrol Aktuator MQTT |

---

## Deskripsi Proyek

Proyek ini bertujuan untuk mengimplementasikan sistem Internet of Things (IoT) yang dapat melakukan monitoring suhu serta mengontrol aktuator melalui komunikasi MQTT.

Node-RED digunakan sebagai platform untuk membuat flow dan Dashboard sebagai antarmuka monitoring serta kontrol. Mosquitto digunakan sebagai MQTT Broker, sedangkan Python digunakan untuk menyimulasikan perangkat IoT yang mengirimkan data suhu dan menerima perintah dari Dashboard.

Sistem memiliki tiga fungsi utama, yaitu:

1. Monitoring suhu secara berkala.
2. Kontrol relay dengan kondisi ON dan OFF.
3. Pengaturan nilai PWM untuk simulasi kecerahan LED.

---

## Teknologi yang Digunakan

| Teknologi | Fungsi |
|---|---|
| Node-RED | Membuat flow dan Dashboard IoT |
| Mosquitto MQTT | Menjadi perantara komunikasi MQTT |
| Python | Simulasi perangkat IoT |
| Paho MQTT | Menghubungkan Python dengan MQTT Broker |
| MQTT | Protokol komunikasi antarperangkat |

---

## Fitur Sistem

### 1. Monitoring Suhu
Program Python mengirimkan data suhu ke MQTT Broker setiap 3 detik. Data diterima oleh Node-RED dan ditampilkan melalui Gauge pada Dashboard.

### 2. Kontrol Relay
Pengguna dapat mengontrol relay melalui Switch pada Dashboard dengan pilihan ON dan OFF. Perintah dikirim melalui MQTT dan diterima oleh program Python untuk menyimulasikan kondisi aktuator.

### 3. Kontrol PWM
Pengguna dapat mengatur nilai PWM melalui Slider dengan rentang 0–255. Nilai tersebut dikirim melalui MQTT untuk menyimulasikan pengaturan kecerahan LED.

---

## Topik MQTT yang Digunakan

| Topik MQTT | Fungsi |
|---|---|
| `iot/2410010525/sensor/suhu` | Pengiriman data suhu |
| `iot/2410010525/aktuator/relay` | Pengiriman perintah relay |
| `iot/2410010525/aktuator/pwm` | Pengiriman nilai PWM |
| `iot/2410010525/status/led` | Pengiriman status simulasi LED |

---

## Struktur Repository

```text
TUGAS_INDIVIDU_IOT_2410010525/
│
├── FLOWS/
│   └── flow_iot_2410010525.json
│
├── PYTHON/
│   └── iot_device.py
│
├── SS/
│   ├── Screenshot_01
│   ├── Screenshot_02
│   ├── ...
│   └── Screenshot_17
│
├── VIDEO/
│   └── 18_Demonstrasi_IoT_2410010525.mp4
│
└── README.md
```

---

## Hasil Pengujian

Berdasarkan proses implementasi dan pengujian, diperoleh hasil sebagai berikut:

- Program Python berhasil terhubung dengan MQTT Broker.
- Data suhu berhasil dikirimkan setiap 3 detik melalui MQTT.
- Node-RED berhasil menerima data suhu.
- Dashboard menyediakan tampilan monitoring suhu dan kontrol aktuator.
- Perintah relay ON berhasil diterima dan menghasilkan simulasi LED menyala.
- Perintah relay OFF berhasil diterima dan menghasilkan simulasi LED mati.
- Nilai PWM berhasil dikirim dan diterima untuk simulasi pengaturan kecerahan LED.

---

## Dokumentasi

Repository ini dilengkapi dengan:

- **FLOWS:** File ekspor konfigurasi Node-RED dalam format JSON.
- **PYTHON:** Source code program Python untuk simulasi perangkat IoT.
- **SS:** 17 screenshot dokumentasi konfigurasi dan pengujian.
- **VIDEO:** Video demonstrasi monitoring suhu dan kontrol aktuator.

---

## Kesimpulan

Implementasi proyek ini menunjukkan bahwa komunikasi MQTT dapat digunakan untuk menghubungkan program simulasi perangkat IoT dengan Dashboard Node-RED.

Sistem berhasil melakukan pengiriman data suhu, monitoring melalui Dashboard, serta simulasi kontrol relay dan pengaturan PWM.

Dengan demikian, proyek ini memberikan pemahaman mengenai penerapan protokol MQTT, integrasi Node-RED, dan pemrograman Python dalam sistem Internet of Things.

---

## Catatan

Pengujian aktuator pada proyek ini menggunakan simulasi program Python. Pengujian tidak dilakukan menggunakan perangkat ESP32 fisik.
