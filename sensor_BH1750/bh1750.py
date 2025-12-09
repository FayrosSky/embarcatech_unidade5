import gpiod  # Biblioteca para GPIO (ex: controlar LED)
import time
import smbus2  # Biblioteca para I2C (leitura BH1750)

# Configuração do barramento I2C e endereço BH1750
BH1750_ADDR = 0x23
CONTINUOUS_HIGH_RES_MODE = 0x10
bus = smbus2.SMBus(1)  # Adaptar conforme sua placa

# Configuração do GPIO via gpiod (exemplo: led no gpiochip2, linha 4)
chip = gpiod.chip('/dev/gpiochip2')
led = chip.get_line(4)

config = gpiod.line_request()
config.consumer = "bh1750_test"
config.request_type = gpiod.line_request.DIRECTION_OUTPUT
led.request(config)

def ler_luminosidade():
    bus.write_byte(BH1750_ADDR, CONTINUOUS_HIGH_RES_MODE)
    time.sleep(0.18)
    data = bus.read_i2c_block_data(BH1750_ADDR, 0x00, 2)
    raw = (data[0] << 8) | data[1]
    return raw / 1.2

try:
    while True:
        lux = ler_luminosidade()
        print(f"Luminosidade: {lux:.2f} lux")

        # Indicador via LED: liga quando luminosidade > 100 lux, desliga caso contrário
        if lux > 100:
            led.set_value(1)
        else:
            led.set_value(0)

        time.sleep(1)

except KeyboardInterrupt:
    print("Encerrando teste BH1750")
    led.set_value(0)
    bus.close()
