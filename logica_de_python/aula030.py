"""
CONSTANTE = "Variáveis" que não vão mudar
Muitas condições no mesmo if (ruim)
    < - Contagem de complexidade (ruim)
"""

Velocidade = 61 # Velocidade atual do carro
local_carro = 100 # local em que o carro esta na estrada

RADAR_1 = 60 # Velocidade máxima da rodar 1
LOCAL_1 = 100 # local onde o radar 1 esta
RADAR_RANGE = 1 # A distância onde o radar pega 

vel_carro_pass_radar_1 = Velocidade > RADAR_1
carro_passou_no_radar_1 = local_carro >= (LOCAL_1 - RADAR_RANGE) and \
            local_carro <= (LOCAL_1 + RADAR_RANGE) # ultiliza '\' paea fazer uma quebra de linha do codigo

if vel_carro_pass_radar_1:
    print("Velocidade do carro passou acima da velocidade do radar 1")

if carro_passou_no_radar_1:
    print("carro passou o radar 1")

if  carro_passou_no_radar_1 and Velocidade > RADAR_1:
    print("Carro multado no radar 1")