from machine import Pin, I2C
import time

i2c = I2C(0, scl=Pin(9), sda=Pin(8), freq=100000) 
address = 0x68

# Inicializamos o minuto_anterior com um valor impossível (como -1) 
# para garantir que a primeira leitura sempre acione o print e atualize a variável.
minuto_anterior = -1

# Loop infinito para monitorar o tempo continuamente
while True:
    # 1. ESCRITA: Aponta para o registrador de minutos (0x01)
    # Criamos um bytearray contendo o endereço de memória que queremos acessar no DS3231
    reg_pointer = bytearray([0x01])
    i2c.writeto(address, reg_pointer)
    
    # 2. LEITURA: Lê o dado do registrador apontado
    # Criamos um bytearray de 1 posição (vazio) para receber o dado do I2C
    buffer_leitura = bytearray(1)
    i2c.readfrom_into(address, buffer_leitura)
    
    # 3. CONVERSÃO: BCD para Decimal
    # O módulo retorna um valor BCD. Exemplo: 45 minutos em BCD é 0x45 (0100 0101 em binário).
    # Precisamos deslocar os 4 bits mais significativos (dezenas) e somar com os 4 bits menos significativos (unidades).
    bcd = buffer_leitura[0]
    minuto_atual = (bcd >> 4) * 10 + (bcd & 0x0F)
    
    # 4. LÓGICA DE COMPARAÇÃO
    # Se o minuto atual for diferente do anterior, executa a ação e atualiza a referência
    if minuto_atual != minuto_anterior:
        print('dif')
        minuto_anterior = minuto_atual
        
    # Pausa de 100ms para evitar sobrecarga no barramento I2C e na CPU do RP2350
    # Como a checagem ocorre várias vezes por segundo, o 'dif' será printado
    # instantaneamente quando o minuto virar no hardware do DS3231.
    time.sleep_ms(100)
