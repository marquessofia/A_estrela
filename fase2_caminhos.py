# Fase 2 — Funções, custo de caminho e f(n) = g(n) + h(n).
#
# Nesta etapa, o programa calcula o custo de uma estrada, o custo total
# de um caminho e os valores usados pela busca A*.

from mapa import mapa_romenia, heuristica_bucareste


def custo_da_estrada(origem, destino):
    """Retorna o custo da estrada entre duas cidades.

    Se não existir uma estrada direta entre as cidades, a função retorna None.
    """
    # Percorre as estradas que saem da cidade de origem.
    for vizinho, custo in mapa_romenia[origem]:
        # Verifica se o vizinho atual é a cidade de destino.
        if vizinho == destino:
            return custo

    # Se o laço terminou sem encontrar o destino, não há estrada direta.
    return None


def custo_do_caminho(caminho):
    """Soma os custos de todas as estradas de um caminho."""
    total = 0

    # range percorre os índices até a penúltima cidade.
    # A estrada de cada cidade vai até a cidade seguinte.
    for i in range(len(caminho) - 1):
        origem = caminho[i]
        destino = caminho[i + 1]
        total += custo_da_estrada(origem, destino)

    return total


def mostrar_g_h_f(caminho):
    """Mostra g(n), h(n) e f(n) para cada cidade do caminho."""
    print(f'  {"cidade":<15} {"g(n)":>5} {"h(n)":>5} {"f(n)":>5}')

    # Calcula os três valores para cada cidade do caminho.
    for i, cidade in enumerate(caminho):
        # g(n) é o custo real percorrido desde Arad até a cidade atual.
        g = custo_do_caminho(caminho[:i + 1])

        # h(n) é a estimativa restante até Bucharest.
        h = heuristica_bucareste[cidade]

        # f(n) combina o custo real e a estimativa:
        # f(n) = g(n) + h(n)
        f = g + h

        print(f'  {cidade:<15} {g:>5} {h:>5} {f:>5}')


if __name__ == '__main__':
    # Dois caminhos possíveis entre Arad e Bucharest.
    caminho_por_fagaras = ['Arad', 'Sibiu', 'Fagaras', 'Bucharest']
    caminho_por_pitesti = [
        'Arad', 'Sibiu', 'Rimnicu Vilcea', 'Pitesti', 'Bucharest'
    ]

    print('Custo por Fagaras:', custo_do_caminho(caminho_por_fagaras), 'km')
    print('Custo por Pitesti:', custo_do_caminho(caminho_por_pitesti), 'km')

    print('\nValores de g(n), h(n) e f(n) no caminho por Pitesti:')
    mostrar_g_h_f(caminho_por_pitesti)
  
