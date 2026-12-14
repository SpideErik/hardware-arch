SENSOR_PIN = AnalogPin.P1
LED_PIN = DigitalPin.P2

INTERVAL_MS = 200
last_sample = 0

# Инициализируем пин P1 сразу при старте, чтобы ползунок появился мгновенно
pins.analog_read_pin(SENSOR_PIN)

serial.redirect_to_usb()
serial.set_baud_rate(BaudRate.BAUD_RATE9600)
serial.write_line("time_ms,raw,voltage,sensor_ok,alarm")

def on_forever():
    global last_sample
    now = input.running_time()
    if now - last_sample >= INTERVAL_MS:
        last_sample = now
        raw = pins.analog_read_pin(SENSOR_PIN)
        voltage = raw * (3.3 / 1023.0)
        voltage_rounded = Math.round(voltage * 1000) / 1000

        sensor_ok = raw > 5 and raw < 1018
        alarm = sensor_ok and voltage > 2.0

        pins.digital_write_pin(LED_PIN, 1 if alarm else 0)

        if alarm:
            music.ring_tone(1000)
        else:
            music.stop_all_sounds()

        line = (
            str(now) + "," + str(raw) + "," + str(voltage_rounded) + ","
            + ("1" if sensor_ok else "0") + "," + ("1" if alarm else "0")
        )
        serial.write_line(line)

basic.forever(on_forever)
