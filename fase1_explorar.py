# Fase 1 — Navegar nos dados do mapa da Romênia.
#
# Este arquivo importa os dados guardados em mapa.py e mostra como
# consultar o dicionário, acessar uma lista de vizinhos, ler uma tupla
# e percorrer os dados com um laço for.

from mapa import mapa_romenia, heuristica_bucareste


# Consulta os vizinhos diretamente pela chave 'Arad'.
# O resultado é uma lista de tuplas no formato:
# (cidade vizinha, custo da estrada).
print('Vizinhos de Arad:', mapa_romenia['Arad'])
print('Heurística de Arad:', heuristica_bucareste['Arad'], 'km')


# Percorre cada tupla da lista de estradas que saem de Arad.
# O desempacotamento separa a tupla em duas variáveis:
# vizinho recebe o nome da cidade e custo recebe a distância.
print('\nEstradas que saem de Arad:')
for vizinho, custo in mapa_romenia['Arad']:
    print(f'  Arad -> {vizinho} = {custo} km')


# Percorre o dicionário inteiro.
# items() fornece a cidade e a lista de estradas correspondente.
# len() conta quantas estradas estão na lista de cada cidade.
print('\nNúmero de estradas de cada cidade:')
for cidade, estradas in mapa_romenia.items():
    print(f'  {cidade:<15} {len(estradas)} estrada(s)')
  
