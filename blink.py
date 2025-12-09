#importamos as bibliotecas necessárias para utilizarmos a labrador
import gpiod

#esta biblioteca permite gerar uma pausa na labrador (um delay)
import time
              
#criamos nossa variável chip, para uso dos recursos da placa
chip = gpiod.chip('/dev/gpiochip2')
led = chip.get_line(4)
              
# configurando a requisição
config = gpiod.line_request()
config.consumer = "led"
              
#ativamos o pino 15 (da labrador), como saída e definimos um apelido para ele
config.request_type = gpiod.line_request.DIRECTION_OUTPUT
led.request(config)
              
#um laço de repetição para 6 iterações
for i in range(0, 6):

#na labrador, acessamos o LED habilitado como saída (led)
#enviamos então, um sinal de 1 para o pin15
	led.set_value(1)

#uma pausa de meio segundo
	time.sleep(0.5)
                 
#enviamos um sinal de 0 para o pin15
	led.set_value(0)
	time.sleep(0.5)