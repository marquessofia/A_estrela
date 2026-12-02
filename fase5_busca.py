# Fase 5 — O laço da busca A*.
#
# Nesta etapa, juntamos as partes anteriores em uma busca automática.
# O programa repete as etapas enquanto houver nós na fronteira:
# 1. escolhe o nó com menor f;
# 2. verifica se ele é o objetivo;
# 3. marca a cidade como explorada;
# 4. gera os vizinhos ainda não explorados;
# 5. adiciona os novos nós à fronteira.

from mapa import mapa_romenia, heuristica_bucareste


def mostrar_fronteira(fronteira):
    """Mostra a fronteira de forma resumida e ordenada pelo valor de f."""
    fronteira_ordenada = sorted(fronteira, key=lambda no: no[0])
    partes = []

    for f, g, cidade, caminho in fronteira_ordenada:
        partes.append(f'{cidade}(f={f}, g={g})')

    if partes:
        print('  Fronteira:', ', '.join(partes))
    else:
        print('  Fronteira: vazia')


def busca_a_estrela(inicio, objetivo, mostrar=True):
    """Retorna o melhor caminho e seu custo usando a busca A*."""
    # Cada nó tem o formato (f, g, cidade, caminho).
    fronteira = [(heuristica_bucareste[inicio], 0, inicio, [inicio])]
    explorados = set()
    iteracao = 0

    while fronteira:
        iteracao += 1

        # O menor valor de f é escolhido para ser analisado.
        fronteira.sort(key=lambda no: no[0])
        f_atual, g_atual, cidade_atual, caminho = fronteira.pop(0)
        h_atual = heuristica_bucareste[cidade_atual]

        if mostrar:
            print(f'\nIteração {iteracao}')
            print(f'  Nó escolhido: {cidade_atual}')
            print(
                f'  g(n) = {g_atual} | '
                f'h(n) = {h_atual} | '
                f'f(n) = {f_atual}'
            )
            print(f'  Caminho: {" -> ".join(caminho)}')

        # O teste é feito quando o nó sai da fronteira.
        # Assim, o algoritmo não para no primeiro caminho encontrado.
        if cidade_atual == objetivo:
            if mostrar:
                print('  Objetivo encontrado!')
            return caminho, g_atual

        # Se a cidade já foi analisada, descarta este nó.
        if cidade_atual in explorados:
            if mostrar:
                print('  Cidade já explorada. Nó descartado.')
            continue

        explorados.add(cidade_atual)

        # Gera os novos nós a partir das estradas da cidade atual.
        for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
            if vizinho in explorados:
                continue

            novo_g = g_atual + custo_estrada
            novo_f = novo_g + heuristica_bucareste[vizinho]
            novo_caminho = caminho + [vizinho]

            fronteira.append((novo_f, novo_g, vizinho, novo_caminho))

            if mostrar:
                print(
                    f'  Adicionado: {vizinho} | '
                    f'g={novo_g}, '
                    f'h={heuristica_bucareste[vizinho]}, '
                    f'f={novo_f}'
                )

        if mostrar:
            print('  Explorados:', sorted(explorados))
            mostrar_fronteira(fronteira)

    # Se a fronteira acabar, não existe caminho até o objetivo.
    return None, float('inf')


if __name__ == '__main__':
    caminho, custo = busca_a_estrela('Arad', 'Bucharest')

    print('\n--- Resultado da Fase 5 ---')
    if caminho:
        print('Caminho:', ' -> '.join(caminho))
        print('Custo:', custo, 'km')
        print('Passos:', len(caminho) - 1)
    else:
        print('Nenhum caminho foi encontrado.')
