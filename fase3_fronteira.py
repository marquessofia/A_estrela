# Fase 3 — O nó e a fronteira.
#
# Nesta etapa, cada nó é representado por uma tupla com quatro partes:
# (f, g, cidade, caminho)
#
# A fronteira é uma lista de nós que aguardam para ser analisados.
# O próximo nó escolhido é aquele que possui o menor valor de f.

from mapa import mapa_romenia, heuristica_bucareste


# O nó inicial começa em Arad.
inicio = 'Arad'
g = 0
h = heuristica_bucareste[inicio]
f = g + h

# A lista [inicio] registra o caminho percorrido até o momento.
no_inicial = (f, g, inicio, [inicio])
fronteira = [no_inicial]

print('Fronteira inicial:')
print(fronteira)


# Retira da fronteira o primeiro nó para expandi-lo.
# pop(0) remove o item que está na posição zero da lista.
f_atual, g_atual, cidade_atual, caminho = fronteira.pop(0)

print('\nNó retirado da fronteira:')
print('f =', f_atual)
print('g =', g_atual)
print('cidade =', cidade_atual)
print('caminho =', caminho)


# Gera um novo nó para cada vizinho da cidade atual.
for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
    novo_g = g_atual + custo_estrada
    novo_h = heuristica_bucareste[vizinho]
    novo_f = novo_g + novo_h
    novo_caminho = caminho + [vizinho]

    fronteira.append((novo_f, novo_g, vizinho, novo_caminho))


print('\nFronteira depois de expandir Arad:')
for no in fronteira:
    print(no)


# Ordena a fronteira pelo valor de f.
# A posição zero da tupla contém o valor usado na ordenação.
fronteira.sort(key=lambda no: no[0])

print('\nFronteira ordenada pelo menor valor de f:')
for no in fronteira:
    print(no)


# Depois da ordenação, o primeiro nó é o próximo candidato à expansão.
proximo = fronteira.pop(0)
print('\nPróximo nó a ser expandido:', proximo[2])
print('Valor de f:', proximo[0])
