Analisando as bibliotecas do DS3231 no GitHub (como as implementações populares do peterhinch),
o coração da comunicação com esse módulo RTC (Real Time Clock) é entender
que os dados de tempo são salvos em formato BCD (Binary-Coded Decimal),
e não em decimais puros. Além disso, o registrador que guarda os minutos é o 0x01.

bytearray([0x01]): Ao contrário do ADS1115 (que usava writeto_mem), 
aqui estamos usando a escrita pura no barramento (writeto). 
O primeiro byte enviado sempre informa ao DS3231 qual a 
"gaveta de memória" que queremos ler na próxima operação.
A gaveta 0x00 é para segundos, 0x01 para minutos e 0x02 para horas.

readfrom_into: É uma forma extremamente eficiente em MicroPython
de fazer a leitura diretamente para dentro de um bytearray 
pré-alocado na memória do seu RP2350, evitando a criação de novos
objetos na memória (o que ajuda a prevenir travamentos por excesso
de Garbage Collection no loop).

Conversão BCD: Sem essa fórmula (bcd >> 4) * 10 + (bcd & 0x0F),
o minuto "15" seria lido pelo RP2350 como "21", pois o chip de
relógio empacota dezenas e unidades em bits separados para economizar espaço.
