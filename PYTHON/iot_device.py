
"""
Simulasi perangkat IoT (pengganti ESP32).
Fungsi:
1. Membaca suhu (simulasi atau DHT22 asli)
2. Mempublikasikan suhu ke topik MQTT setiap 3 detik
3. Subscribe ke topik kontrol relay dan PWM
"""

import time
import random
import threading
import paho.mqtt.client as mqtt

# ================= KONFIGURASI =================
MQTT_BROKER = "localhost"
MQTT_PORT = 1883
MQTT_CLIENT_ID = "PythonDevice-001"

TOPIC_SUHU = "iot/2410010525/sensor/suhu"
TOPIC_RELAY = "iot/2410010525/aktuator/relay"
TOPIC_STATUS = "iot/2410010525/status/led"
TOPIC_PWM = "iot/2410010525/aktuator/pwm"

INTERVAL_PUBLISH = 3

# ================= STATE GLOBAL =================
led_state = "OFF"
pwm_value = 0

# ================= CALLBACK MQTT =================
def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("[MQTT] Terhubung ke broker")
        client.subscribe(TOPIC_RELAY, qos=0)
        client.subscribe(TOPIC_PWM, qos=0)
        print(f"[MQTT] Subscribe ke topik: {TOPIC_RELAY}")
        print(f"[MQTT] Subscribe ke topik: {TOPIC_PWM}")
    else:
        print(f"[MQTT] Gagal terhubung, kode: {rc}")


def on_message(client, userdata, msg):
    global led_state, pwm_value

    payload = msg.payload.decode("utf-8").strip()
    print(f"[MQTT] Pesan masuk [{msg.topic}]: {payload}")

    # Kontrol Relay
    if msg.topic == TOPIC_RELAY:
        if payload in ("ON", "1"):
            led_state = "ON"
            print("[AKTUATOR] LED MENYALA")

        elif payload in ("OFF", "0"):
            led_state = "OFF"
            print("[AKTUATOR] LED MATI")

        else:
            print(f"[AKTUATOR] Perintah Relay tidak dikenal: {payload}")
            return

        client.publish(TOPIC_STATUS, led_state, qos=0)
        print(f"[MQTT] Publish status: {TOPIC_STATUS} -> {led_state}")

    # Kontrol PWM
    elif msg.topic == TOPIC_PWM:
        try:
            pwm_value = int(payload)

            if 0 <= pwm_value <= 255:
                print(f"[AKTUATOR] Nilai PWM: {pwm_value}")
                print(f"[AKTUATOR] Kecerahan LED simulasi: {pwm_value}/255")
            else:
                print("[AKTUATOR] Nilai PWM harus 0 sampai 255")

        except ValueError:
            print(f"[AKTUATOR] Nilai PWM tidak valid: {payload}")

def on_disconnect(client, userdata, rc):
    print(f"[MQTT] Terputus (kode: {rc}). Mencoba reconnect...")


# ================= PEMBACAAN SENSOR =================
def baca_suhu():
    """
    Simulasi pembacaan suhu DHT22.
    """
    base = 27.0
    noise = random.uniform(-1.5, 1.5)
    return round(base + noise, 2)


# ================= THREAD PUBLISH SENSOR =================
def publish_loop(client):
    while True:
        suhu = baca_suhu()

        if suhu is not None:
            client.publish(TOPIC_SUHU, str(suhu), qos=0)
            print(f"[SENSOR] Publish suhu: {TOPIC_SUHU} -> {suhu} °C")

        time.sleep(INTERVAL_PUBLISH)


# ================= MAIN =================
def main():
    client = mqtt.Client(
        callback_api_version=mqtt.CallbackAPIVersion.VERSION1,
        client_id=MQTT_CLIENT_ID,
        protocol=mqtt.MQTTv311
    )

    client.on_connect = on_connect
    client.on_message = on_message
    client.on_disconnect = on_disconnect

    print(f"[MQTT] Menghubungkan ke {MQTT_BROKER}:{MQTT_PORT}...")

    client.connect(MQTT_BROKER, MQTT_PORT, keepalive=60)

    client.loop_start()

    time.sleep(1)

    publisher = threading.Thread(
        target=publish_loop,
        args=(client,),
        daemon=True
    )
    publisher.start()

    try:
        while True:
            time.sleep(1)

    except KeyboardInterrupt:
        print("\n[MAIN] Menghentikan program...")
        client.loop_stop()
        client.disconnect()


if __name__ == "__main__":
    main()
