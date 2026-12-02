# Fase 4 — Expandir um nó.
#
# Expandir um nó significa analisar os vizinhos da cidade atual
# e criar novos nós para os vizinhos que ainda não foram explorados.
#
# Nesta etapa também usamos um conjunto (set) chamado explorados.
# Ele registra as cidades que já foram analisadas e ajuda a evitar
# caminhos repetidos.

from mapa import mapa_romenia, heuristica_bucareste


def expandir(no, explorados):
    """Cria os nós vizinhos de um nó que ainda não foram explorados."""
    f_atual, g_atual, cidade_atual, caminho = no
    filhos = []

    # Percorre todas as estradas que saem da cidade atual.
    for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
        # Se a cidade já foi explorada, pula para o próximo vizinho.
        if vizinho in explorados:
            continue

        # Calcula o custo real e o custo estimado do novo nó.
        novo_g = g_atual + custo_estrada
        novo_f = novo_g + heuristica_bucareste[vizinho]
        novo_caminho = caminho + [vizinho]

        # Adiciona o novo nó à lista de filhos.
        filhos.append((novo_f, novo_g, vizinho, novo_caminho))

    return filhos


def mostrar_fronteira(fronteira):
    """Mostra a fronteira de forma resumida."""
    partes = []

    for f, g, cidade, caminho in fronteira:
        partes.append(f'{cidade}(f={f})')

    print('Fronteira:', ', '.join(partes))


if __name__ == '__main__':
    inicio = 'Arad'

    # A fronteira começa com o nó inicial.
    fronteira = [(heuristica_bucareste[inicio], 0, inicio, [inicio])]

    # O conjunto começa vazio porque nenhuma cidade foi explorada.
    explorados = set()

    # Fazemos três rodadas manualmente para observar o funcionamento.
    for rodada in range(3):
        fronteira.sort(key=lambda no: no[0])
        no = fronteira.pop(0)
        cidade = no[2]

        # Registra a cidade antes de gerar os próximos nós.
        explorados.add(cidade)

        print(f'Rodada {rodada + 1}: expandindo {cidade}')

        # Adiciona à fronteira os filhos do nó atual.
        fronteira.extend(expandir(no, explorados))
        mostrar_fronteira(fronteira)
        print('Explorados:', sorted(explorados))
        print()
      
